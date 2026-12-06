# MeshWeaver Architecture

MeshWeaver is a decentralized task broker.

Components:

1. UDP Peer Discovery
2. Kademlia DHT
3. Gossip Metrics
4. Remote Task Execution
5. Failure Recovery
6. Replay Protection
7. CLI Interface
8. Dashboard

Task Flow:

Client
 ↓
CLI
 ↓
Task Router
 ↓
Selected Peer
 ↓
Result Returned


# MeshWeaver Architecture

Layers

- CLI / Dashboard
- Task Router
- Gossip Engine
- Kademlia DHT
- Security Layer
- UDP Control Plane
- TCP Task Plane

Task Flow

1. Submit task
2. Choose worker
3. TASK_OFFER
4. TASK_ACCEPT
5. Execute remotely
6. Return result
7. Retry if worker fails
