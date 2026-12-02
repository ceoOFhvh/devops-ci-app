"""HTTP-╨┐╤А╨╕╨╗╨╛╨╢╨╡╨╜╨╕╨╡ ╨┤╨╗╤П ╨┐╤А╨╛╨▓╨╡╤А╨║╨╕ CI-╨║╨╛╨╜╨▓╨╡╨╣╨╡╤А╨░."""

from flask import Flask, jsonify


def create_app():
    """╨б╨╛╨╖╨┤╨░╤С╤В ╨╕ ╨╜╨░╤Б╤В╤А╨░╨╕╨▓╨░╨╡╤В ╤Н╨║╨╖╨╡╨╝╨┐╨╗╤П╤А ╨┐╤А╨╕╨╗╨╛╨╢╨╡╨╜╨╕╤П."""
    application = Flask(__name__)

    @application.get("/health")
    def health():
        """╨Т╨╛╨╖╨▓╤А╨░╤Й╨░╨╡╤В ╤А╨╡╨╖╤Г╨╗╤М╤В╨░╤В ╨┐╤А╨╛╨▓╨╡╤А╨║╨╕ ╤А╨░╨▒╨╛╤В╨╛╤Б╨┐╨╛╤Б╨╛╨▒╨╜╨╛╤Б╤В╨╕."""
        return jsonify(status="ok")

    @application.get("/")
    def index():
        """╨Т╨╛╨╖╨▓╤А╨░╤Й╨░╨╡╤В ╤Б╨▓╨╡╨┤╨╡╨╜╨╕╤П ╨╛ ╤Б╨╗╤Г╨╢╨▒╨╡."""
        return jsonify(
            service="devops-ci-app",
            version="1.0.0",
            status="running",
        )

    return application


app = create_app()
