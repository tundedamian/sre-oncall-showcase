# Monitoring and Alerting Best Practices

## Alerting Philosophy

### The Three Pillars of Alerting
1. **Actionable**: Every alert should prompt a specific action
2. **Urgent**: Alerts should require immediate attention
3. **Investigable**: Alerts should provide enough context to troubleshoot

### Alert Fatigue Prevention
- Implement proper threshold tuning to avoid noise
- Use alert grouping to reduce duplicate notifications
- Configure appropriate time-based suppressions
- Regularly review and retire unused alerts

## Sample Alert Configurations

### Application-Level Alerts

#### HTTP Error Rate Spike
```
ALERT HighHttpErrorRate
IF http_requests:rate5m > 0.1
FOR 5m
LABELS { severity = "critical" }
ANNOTATIONS {
  summary = "High HTTP error rate detected",
  description = "HTTP error rate is {{ $value }} over the last 5 minutes"
}
```

#### Response Time Degradation
```
ALERT HighHttpResponseTime
IF http_request_duration_seconds:95quantile > 1.0
FOR 10m
LABELS { severity = "warning" }
ANNOTATIONS {
  summary = "HTTP response time degradation",
  description = "95th percentile response time is {{ $value }}s"
}
```

#### Application Memory Usage
```
ALERT HighApplicationMemory
IF process_resident_memory_bytes / (1024*1024) > 1000
FOR 5m
LABELS { severity = "warning" }
ANNOTATIONS {
  summary = "Application high memory usage",
  description = "Process memory usage is {{ $value }} MB"
}
```

### Infrastructure-Level Alerts

#### Host CPU Utilization
```
ALERT HighCpuUsage
IF 100 - (avg by(instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100) > 80
FOR 5m
LABELS { severity = "warning" }
ANNOTATIONS {
  summary = "High CPU usage on {{ $labels.instance }}",
  description = "CPU usage is {{ $value }}%"
}
```

#### Disk Space
```
ALERT DiskSpaceExceeded
IF (node_filesystem_size_bytes - node_filesystem_free_bytes) / node_filesystem_size_bytes * 100 > 90
FOR 5m
LABELS { severity = "critical" }
ANNOTATIONS {
  summary = "Disk space critical on {{ $labels.instance }}",
  description = "Disk usage is {{ $value }}%"
}
```

#### Host Memory
```
ALERT HighMemoryUsage
IF (node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes) / node_memory_MemTotal_bytes * 100 > 90
FOR 5m
LABELS { severity = "critical" }
ANNOTATIONS {
  summary = "High memory usage on {{ $labels.instance }}",
  description = "Memory usage is {{ $value }}%"
}
```

## Service Level Indicators (SLIs) and Service Level Objectives (SLOs)

### Availability SLI
- Measure: Percentage of successful requests over total requests
- Target: 99.9% for critical services
- Measurement window: 28 days

### Latency SLI
- Measure: 95th percentile of request latency
- Target: < 200ms for 95% of requests
- Measurement window: 28 days

### Error Rate SLI
- Measure: Percentage of failed requests
- Target: < 0.1% of requests are errors
- Measurement window: 28 days

## Dashboard Examples

### On-Call Dashboard Requirements
- Service health overview
- Current alert status
- System performance metrics
- Recent incident history
- Escalation contact information

### Key Metrics to Monitor
- Request rate, error rate, and duration (RED metrics)
- Resource utilization (CPU, memory, disk, network)
- Queue lengths and processing rates
- Database connection pool metrics
- Cache hit/miss ratios

## Alert Routing and Escalation

### Alert Routing Rules
- Route application alerts to application team
- Route infrastructure alerts to platform team
- Route specific service alerts to service owners
- Route business metric alerts to product teams

### Escalation Timeouts
- Critical alerts: Escalate after 5 minutes if unacknowledged
- High alerts: Escalate after 15 minutes if unacknowledged
- Medium alerts: Escalate after 30 minutes if unacknowledged

## Alert Notification Channels

### Notification Methods
1. **Primary**: PagerDuty/Splunk On-Call for critical alerts
2. **Secondary**: Slack/Teams for non-critical alerts
3. **Tertiary**: Email for information-only alerts

### Contact Preferences
- Critical incidents: Phone/Text (PagerDuty)
- High incidents: Phone/Slack combination
- Medium incidents: Slack notification
- Low incidents: Email digest

## Alert Tuning Process

### Ongoing Alert Review
1. Weekly: Review alert firing frequency
2. Monthly: Assess alert effectiveness
3. Quarterly: Comprehensive alert audit
4. After incidents: Review and tune related alerts

### Alert Retirements
- Alerts causing alert fatigue without actionable value
- Duplicate alerts serving the same purpose
- Outdated alerts for decommissioned services
- Alerts with high false positive rates

## Integration Examples

### PagerDuty Configuration
```
Services:
- Critical Service: 5-minute escalation, phone notifications
- Standard Service: 15-minute escalation, phone and Slack
- Monitoring Service: 30-minute escalation, Slack only

Escalation Policies:
- Level 1: Primary on-call
- Level 2: Senior engineer
- Level 3: Engineering manager
- Level 4: Director (for business-critical issues)
```

### Slack Integration
```
Channels:
- #incidents-internal: For internal team incident coordination
- #incidents-status: For customer-facing status updates
- #on-call-alerts: For all alert notifications

Bots:
- Alert bot: For automatic alert posting
- Status bot: For service status updates
- Roster bot: For current on-call information
```