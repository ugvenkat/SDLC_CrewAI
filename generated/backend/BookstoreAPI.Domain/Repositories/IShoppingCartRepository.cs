using System;
using System.Threading.Tasks;
using BookstoreAPI.Domain.Entities;

namespace BookstoreAPI.Domain.Repositories
{
    public interface IShoppingCartRepository : IRepository<ShoppingCart>
    {
        Task<ShoppingCart> GetByUserIdAsync(Guid userId);
        Task<ShoppingCart> GetWithItemsAsync(Guid cartId);
    }
}