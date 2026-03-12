namespace BookstoreAPI.Domain.Enums;

public enum NotificationType
{
    OrderConfirmation = 1,
    PaymentConfirmation = 2,
    ShippingUpdate = 3,
    DeliveryConfirmation = 4,
    ReturnConfirmation = 5,
    RefundConfirmation = 6,
    AccountCreated = 7,
    PasswordReset = 8
}