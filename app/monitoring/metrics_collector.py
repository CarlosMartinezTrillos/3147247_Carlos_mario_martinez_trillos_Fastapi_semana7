
from prometheus_client import CollectorRegistry, Counter, Histogram, Gauge, generate_latest
import psutil, asyncio

class MetricsCollector:
    def __init__(self):
        self.registry = CollectorRegistry()
        self.http_requests = Counter('http_requests_total','Total HTTP requests',['method','endpoint'], registry=self.registry)
        self.request_duration = Histogram('http_request_duration_seconds','Request duration',['method','endpoint'], registry=self.registry)
        self.cpu = Gauge('cpu_usage_percent','CPU usage percent', registry=self.registry)
        self.memory = Gauge('memory_usage_bytes','Memory usage', registry=self.registry)
        # start background
        asyncio.create_task(self._collect_system_metrics())

    async def _collect_system_metrics(self):
        while True:
            try:
                self.cpu.set(psutil.cpu_percent(interval=1))
                self.memory.set(psutil.virtual_memory().used)
            except Exception:
                pass
            await asyncio.sleep(10)

    def record_request(self, method, endpoint, duration):
        self.http_requests.labels(method=method, endpoint=endpoint).inc()
        self.request_duration.labels(method=method, endpoint=endpoint).observe(duration)

    def get_metrics(self):
        return generate_latest(self.registry).decode('utf-8')

metrics_collector = MetricsCollector()
