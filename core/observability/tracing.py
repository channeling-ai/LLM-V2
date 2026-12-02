"""#08 분산 트레이싱 — OpenTelemetry TracerProvider 설정.

BE(Spring)와 동일하게 OTLP로 Tempo에 트레이스 발행.
Kafka 경계는 FastStream KafkaTelemetryMiddleware가 W3C traceparent를 추출/주입 → BE와 한 trace로 연결.
"""
import os

from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

# BE는 http://localhost:4318/v1/traces . FastAPI가 호스트 실행이면 동일, 컨테이너면 host.docker.internal.
OTLP_ENDPOINT = os.getenv("OTLP_TRACING_ENDPOINT", "http://localhost:4318/v1/traces")

resource = Resource.create({"service.name": "channeling-llm"})

tracer_provider = TracerProvider(resource=resource)
tracer_provider.add_span_processor(
    BatchSpanProcessor(OTLPSpanExporter(endpoint=OTLP_ENDPOINT))
)
trace.set_tracer_provider(tracer_provider)
