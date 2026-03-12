using BookstoreAPI.Application.DTOs.Orders;

namespace BookstoreAPI.Application.Interfaces.Services;

public interface IOrderService
{
    Task<OrderDto> GetByIdAsync(Guid id);
    Task<OrderDto?> GetByOrderNumberAsync(string orderNumber);
    Task<List<OrderDto>> GetOrdersByUserIdAsync(Guid userId);
    Task<List<OrderDto>> GetAllOrdersAsync();
    Task<OrderDto> CreateOrderAsync(Guid userId, CreateOrderDto createOrderDto);
    Task<OrderDto> UpdateOrderStatusAsync(Guid id, UpdateOrderStatusDto updateOrderStatusDto);
    Task<bool> CancelOrderAsync(Guid id);
}