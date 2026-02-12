# engine.py
class Engine:
    """Main class for managing Aurora Insights components."""

    def __init__(self):
        self.data_ingestion = DataIngestion()
        self.data_processing = DataProcessing()
        self.data_visualization = DataVisualization()
        self.predictive_analytics = PredictiveAnalytics()
        self.business_intelligence = BusinessIntelligence()

    def ingest_data(self, data_source):
        """Ingest data from the specified source."""
        try:
            return self.data_ingestion.process(data_source)
        except Exception as e:
            print(f"Error ingesting data: {e}")
            raise

    def process_data(self, data):
        """Process the given data."""
        try:
            return self.data_processing.transform(data)
        except Exception as e:
            print(f"Error processing data: {e}")
            raise

    def visualize_data(self, data):
        """Visualize the processed data."""
        try:
            self.data_visualization.display(data)
        except Exception as e:
            print(f"Error visualizing data: {e}")
            raise

    def analyze_predictively(self, data):
        """Perform predictive analysis on the data."""
        try:
            return self.predictive_analytics.predict(data)
        except Exception as e:
            print(f"Error performing predictive analysis: {e}")
            raise

    def generate_bi_report(self, result):
        """Generate a business intelligence report based on the analysis result."""
        try:
            return self.business_intelligence.report(result)
        except Exception as e:
            print(f"Error generating BI report: {e}")
            raise