class SendEmail:

    def _connect(self):
        print("Connecting to server...")

    def _authenticate(self):
        print("authenticating the user")

    def send_email(self):
        self._connect()
        self._authenticate()
        print("Email sent successfully")
        self._disconnect()

    def _disconnect(self):
        print("Disconnected from the server")

Email = SendEmail()
Email.send_email()
