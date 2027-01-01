---
name: stability
description: Runtime health, shared dependencies, failure recovery and disk pressure.
---

# Runtime stability

- Packaging can change resource paths and dependency resolution. A health check on the shipped artifact after startup catches failures a test harness can miss.
- Hosts, runner labels, secrets and databases can serve several projects. Partial configuration changes can leave consumers on incompatible versions. A PID with its parent and start time distinguishes a service from another process with the same name.
- A DNS zone export preserves the original records. Cached values can remain visible for the old TTL even after authoritative servers change.
- A cached fallback can outlive an outage. A heartbeat tied to the success of the failing job cannot report its absence.
- Disk exhaustion can look like a compiler failure. `xcrun simctl list devices -j` includes device UDIDs. Runtime identifiers refer to a different resource. DerivedData and shared build caches can belong to multiple checkouts.

[Operations notes](lessons.md)
