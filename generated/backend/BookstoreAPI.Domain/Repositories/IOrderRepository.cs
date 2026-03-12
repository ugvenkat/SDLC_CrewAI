using System;
using System.Collections.Generic;
using System.Threading.Tasks;
using BookstoreAPI.Domain.Entities;
using BookstoreAPI.Domain.Enums;

namespace BookstoreAPI.Domain.Repositories
{
    public interface IOrderRepository : IRepository<Order>
    {
        Task<IEnumerable<Order>> GetByUserIdAsync(Guid userId);
        Task<IEnumerable<Order>> GetByStatusAsync(OrderStatus status);
        Task<Order> GetWithItemsAsync(Guid orderId);
    }
}