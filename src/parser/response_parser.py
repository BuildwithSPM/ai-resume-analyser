class ResponseParser:
    """
    Parses OpenAI SDK Response objects.
    """

    def extract_text(self, response):
        """
        Extract plain text from the Response object.
        """
        return response.output_text