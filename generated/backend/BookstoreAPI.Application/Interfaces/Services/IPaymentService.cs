using BookstoreAPI.Application.DTOs.Orders;

namespace BookstoreAPI.Application.Interfaces.Services;

public interface IPaymentService
{
    Task<PaymentResultDto> ProcessPaymentAsync(decimal amount, PaymentDetailsDto paymentDetails);
    Task<PaymentResultDto> RefundPaymentAsync(string transactionId, decimal amount);
    Task<PaymentStatusDto> GetPaymentStatusAsync(string transactionId);
}