
# 1. 启动 Jaeger all-in-one（Docker）
docker run -d --name jaeger \
  -p 16686:16686 \
  -p 4317:4317 \
  jaegertracing/all-in-one:1.57

# 2. 安装 Python 依赖
pip install opentelemetry-api opentelemetry-sdk \
  opentelemetry-exporter-otlp-proto-grpc

# 3. 运行带追踪的审查脚本（在代码清单 24-2 基础上加 TelemetryConfig）
python review_with_telemetry.py

# 4. 打开浏览器查看追踪
# http://localhost:16686
# 在 Jaeger UI 中选择服务名，查看 trace 详情