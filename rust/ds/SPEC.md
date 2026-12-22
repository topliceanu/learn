# Spec: DS

## Peer to peer network

A peer is a entity that can connect to other peers over the configured transport, send message to them and receive messages from them.
A peer has a id (uniquely generated using a UUID).

Transport is another abstraction that handles moving data from one peer to another. There are multiple implementations: UDP, TCP or "in-memory". 
UDP requires an IP and a port to bootstrap the current peer and a set of other IPs/ports for the other peers in the network.
TCP also requires IP/port pair for itself and the other peers in the network.

The "in-memory" transport only requires the IDs of the other peers and is able to send messages to them dirrectly bypassing the TCP/IP stack. In the in-memory mode, the peers will run as threads in the same process and will simply exchange pointers to array locations of the messages instead of sending the messages.

The interface of a transport contains a way to connect to another peer, this creates a stream, or a logical connection. A stream has a way to send a message and receive a message over it.

A peer is initialized with a collection of transport instances, indexed by the peer id. 

A message is simple byte array and metadata. For now the metadata is just the sender id






