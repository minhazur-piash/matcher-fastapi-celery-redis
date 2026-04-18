
# FastAPI + Celery + Redis Template

A production-ready template project to quickly start building distributed applications with FastAPI, Celery, and Redis. This template provides a robust foundation for building scalable, fault-tolerant microservices with asynchronous task processing capabilities.

## 🎯 Purpose

This template is designed for developers who need to:
- Build high-performance REST APIs with background task processing
- Handle long-running operations without blocking API responses
- Scale different components independently based on load
- Implement reliable message queuing and task distribution
- Monitor and manage distributed tasks effectively

## 🏗️ Architecture Overview

The project implements a distributed architecture where FastAPI, Celery workers, and Redis run as separate instances, ensuring reliability, scalability, and fault tolerance.

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           Production Environment                        │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌──────────────┐         ┌──────────────┐         ┌──────────────┐  │
│  │   Client     │         │   Client     │         │   Client     │  │
│  │  (Browser/   │         │  (Browser/   │         │  (Browser/   │  │
│  │   Mobile)    │         │   Mobile)    │         │   Mobile)    │  │
│  └──────┬───────┘         └──────┬───────┘         └──────┬───────┘  │
│         │                        │                         │          │
│         └────────────────────────┼─────────────────────────┘          │
│                                  │                                     │
│                                  ▼                                     │
│                     ┌───────────────────────┐                         │
│                     │    Load Balancer      │                         │
│                     │     (nginx/ALB)       │                         │
│                     └───────────┬───────────┘                         │
│                                  │                                     │
│         ┌────────────────────────┼────────────────────────┐          │
│         ▼                        ▼                         ▼          │
│  ┌──────────────┐        ┌──────────────┐        ┌──────────────┐   │
│  │  FastAPI #1  │        │  FastAPI #2  │        │  FastAPI #3  │   │
│  │   Instance   │        │   Instance   │        │   Instance   │   │
│  │              │        │              │        │              │   │
│  │  - REST API  │        │  - REST API  │        │  - REST API  │   │
│  │  - WebSocket │        │  - WebSocket │        │  - WebSocket │   │
│  │  - Task      │        │  - Task      │        │  - Task      │   │
│  │    Producer  │        │    Producer  │        │    Producer  │   │
│  └──────┬───────┘        └──────┬───────┘        └──────┬───────┘   │
│         │                        │                         │          │
│         └────────────────────────┼─────────────────────────┘          │
│                                  │                                     │
│                                  ▼                                     │
│                     ┌───────────────────────┐                         │
│                     │     Redis Cluster     │                         │
│                     │   (Message Broker)    │                         │
│                     │                       │                         │
│                     │  - Task Queue         │                         │
│                     │  - Result Backend     │                         │
│                     │  - Cache Layer        │                         │
│                     │  - Pub/Sub Channel    │                         │
│                     └───────────┬───────────┘                         │
│                                  │                                     │
│         ┌────────────────────────┼────────────────────────┐          │
│         ▼                        ▼                         ▼          │
│  ┌──────────────┐        ┌──────────────┐        ┌──────────────┐   │
│  │Celery Worker │        │Celery Worker │        │Celery Worker │   │
│  │      #1      │        │      #2      │        │      #3      │   │
│  │              │        │              │        │              │   │
│  │ - Task       │        │ - Task       │        │ - Task       │   │
│  │   Execution  │        │   Execution  │        │   Execution  │   │
│  │ - Auto-retry │        │ - Auto-retry │        │ - Auto-retry │   │
│  │ - Logging    │        │ - Logging    │        │ - Logging    │   │
│  └──────────────┘        └──────────────┘        └──────────────┘   │
│                                                                        │
│                     ┌───────────────────────┐                         │
│                     │    Flower Monitor     │                         │
│                     │   (Celery Dashboard)  │                         │
│                     │                       │                         │
│                     │  - Task Monitoring    │                         │
│                     │  - Worker Status      │                         │
│                     │  - Queue Metrics      │                         │
│                     └───────────────────────┘                         │
│                                                                        │
└─────────────────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### Using Docker Compose (Recommended)

```bash
# Clone the repository
git clone <repository-url>
cd matcher

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop all services
docker-compose down
```

### Local Development Setup

1. **Install dependencies:**
```bash
pip install -e .
# or using uv
uv sync
```

2. **Start Redis:**
```bash
docker run -d -p 6379:6379 redis:7-alpine
```

3. **Start Celery Worker:**
```bash
celery -A celery_worker.celery_app worker --loglevel=info
```

4. **Start Flower (optional):**
```bash
celery -A celery_worker.celery_app flower
```

5. **Run FastAPI:**
```bash
python main.py
```

## 📋 Features

### Core Components

- **FastAPI Application**: High-performance async REST API framework
- **Celery Workers**: Distributed task queue for background processing
- **Redis**: Message broker and result backend
- **Flower**: Real-time monitoring of Celery clusters
- **Docker Compose**: Orchestration for local development

### Key Capabilities

- ✅ Asynchronous task processing
- ✅ Horizontal scaling of workers
- ✅ Task retry mechanisms
- ✅ Real-time task monitoring
- ✅ WebSocket support for live updates
- ✅ Environment-based configuration
- ✅ Container-ready deployment
- ✅ Health checks and auto-restart

## 🔌 API Endpoints

### Task Management
- `GET /matches/find` - Submit a new matching task
- `GET /matches/status?task_id={task_id}` - Check task status
- `WS /matches/we/result/{task_id}` - WebSocket for real-time results

### Documentation
- `GET /docs` - Interactive API documentation (Swagger UI)
- `GET /redoc` - Alternative API documentation (ReDoc)

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Redis Configuration
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0

# Celery Configuration
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0
CELERY_TASK_SERIALIZER=json
CELERY_RESULT_SERIALIZER=json
CELERY_ACCEPT_CONTENT=["json"]
CELERY_TIMEZONE=UTC
CELERY_ENABLE_UTC=True
```

## 📊 Monitoring

### Flower Dashboard
Access the Celery monitoring dashboard at: `http://localhost:5555`

Features:
- Real-time task monitoring
- Worker pool statistics
- Task success/failure rates
- Queue length monitoring
- Task execution history

### Health Checks
- Redis: `redis-cli ping`
- FastAPI: `GET /health`
- Celery: Check via Flower dashboard

## 🏭 Production Deployment

### Scaling Recommendations

1. **FastAPI Instances**: Scale based on API request load
2. **Celery Workers**: Scale based on task queue length
3. **Redis**: Consider Redis Sentinel or Cluster for HA

### Best Practices

- Use separate Redis instances for cache and message broker
- Implement circuit breakers for external service calls
- Set up proper logging and monitoring (ELK, Prometheus)
- Use connection pooling for database connections
- Implement rate limiting on API endpoints
- Set appropriate task timeouts and retry policies

## 🐳 Docker Configuration

### Services
- `redis`: Redis server for message broker
- `celery_worker`: Celery worker instances
- `flower`: Celery monitoring dashboard
- `fastapi`: API server (add to docker-compose.yml)

### Volumes
- `redis_data`: Persistent Redis storage

## 📚 Project Structure

```
matcher/
├── celery_worker.py       # Celery app and task definitions
├── matching_router.py     # FastAPI router for matching endpoints
├── main.py               # FastAPI application entry point
├── docker-compose.yml    # Docker services orchestration
├── Dockerfile           # Celery worker container
├── .env                 # Environment configuration
├── pyproject.toml       # Python dependencies
└── celery_worker/       # Worker-specific files
    ├── requirements.txt # Worker dependencies
    └── Dockerfile_celery # Alternative Dockerfile
```

## 🤝 Contributing

This is a template project designed to help you quickly start building distributed applications. Feel free to fork and modify according to your needs.

## 📝 License

This template is provided as-is for educational and development purposes.

## 🔮 Future Enhancements

- [ ] Add PostgreSQL/MongoDB integration
- [ ] Implement API authentication (JWT/OAuth2)
- [ ] Add Kubernetes deployment manifests
- [ ] Include CI/CD pipeline configuration
- [ ] Add comprehensive test suite
- [ ] Implement distributed tracing (Jaeger/Zipkin)
- [ ] Add metrics collection (Prometheus/Grafana)

---

**Note**: This is a template project. Customize it according to your specific requirements and always follow security best practices when deploying to production.