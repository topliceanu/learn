use tokio::net::UdpSocket;
use std::io;
use std::net::SocketAddr;

async fn run_server(addr: SocketAddr) -> io::Result<()> {
    let socket = UdpSocket::bind(addr).await?;
    println!("Server listening on {}", addr);

    let mut buf = [0u8; 1024];

    loop {
        let (len, peer) = socket.recv_from(&mut buf).await?;
        let msg = String::from_utf8_lossy(&buf[..len]);
        println!("Received from {}: {}", peer, msg);

        // Echo back to the client
        let response = format!("Echo: {}", msg);
        socket.send_to(response.as_bytes(), peer).await?;
    }
}

async fn run_client(server_addr: SocketAddr) -> io::Result<()> {
    let socket = UdpSocket::bind("0.0.0.0:0").await?;
    println!("Client bound to {}", socket.local_addr()?);

    let messages = vec!["Hello!", "UDP is connectionless", "Rust + Tokio is awesome"];

    for msg in messages {
        println!("Client sending: {}", msg);
        socket.send_to(msg.as_bytes(), server_addr).await?;

        let mut buf = [0u8; 1024];
        let (len, peer) = socket.recv_from(&mut buf).await?;
        let response = String::from_utf8_lossy(&buf[..len]);
        println!("Client received from {}: {}", peer, response);

        tokio::time::sleep(std::time::Duration::from_secs(1)).await;
    }

    Ok(())
}

#[tokio::main]
async fn main() -> io::Result<()> {
    let server_addr: SocketAddr = "127.0.0.1:8080".parse().unwrap();

    // Run server in a background task
    let server_handle = tokio::spawn(async move {
        if let Err(e) = run_server(server_addr).await {
            eprintln!("Server error: {}", e);
        }
    });

    // Small delay to ensure server is up
    tokio::time::sleep(std::time::Duration::from_millis(100)).await;

    // Run client
    if let Err(e) = run_client(server_addr).await {
        eprintln!("Client error: {}", e);
    }

    // In a real app, you'd want to shut down the server gracefully.
    // For this example, we'll just abort the server task.
    server_handle.abort();
    println!("Done.");

    Ok(())
}
