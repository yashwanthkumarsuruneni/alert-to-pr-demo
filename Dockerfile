FROM python:3.13-slim
WORKDIR /app
COPY orders/ orders/
USER 65534
ENV PYTHONDONTWRITEBYTECODE=1
EXPOSE 8080
CMD ["python", "-u", "-m", "orders.server"]
