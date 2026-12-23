"""Kafka -> Spark Structured Streaming eligibility updates, watermark + exactly-once Delta sink."""
# readStream format kafka, withWatermark(event_time,'10 minutes'), writeStream delta merge
