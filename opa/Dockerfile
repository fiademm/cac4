FROM openpolicyagent/opa:latest

# Copy policies
COPY policies /policies

# Health check will validate policies at runtime instead
HEALTHCHECK --interval=5s --timeout=3s \
  CMD ["opa", "eval", "--fail-defined", "--data", "/policies", "data.system.health"]

# Explicit command (no shell needed)
CMD ["run", "--server", "--addr=0.0.0.0:8181", "/policies"]