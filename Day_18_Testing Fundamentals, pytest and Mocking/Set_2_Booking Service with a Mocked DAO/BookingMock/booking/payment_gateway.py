
class PaymentGateway:

    def charge(self, user_id, amount):
        raise NotImplementedError

    def refund(self, user_id, amount):
        raise NotImplementedError
