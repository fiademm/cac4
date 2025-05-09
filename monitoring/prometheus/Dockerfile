FROM prom/prometheus:latest

# Copy our scrape config into the container
COPY prometheus.yml /etc/prometheus/prometheus.yml

# Expose Prometheus UI port
EXPOSE 9090

CMD ["--config.file=/etc/prometheus/prometheus.yml"]
