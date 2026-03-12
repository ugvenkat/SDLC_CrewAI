using BookstoreAPI.Domain.Entities;

namespace BookstoreAPI.Application.Interfaces.Repositories;

public interface ICartRepository
{
    Task<Cart?> GetByUserIdAsync(Guid userId);
    Task<Cart?> GetByIdAsync(Guid id);
    Task<Cart> CreateAsync(Cart cart);
    Task<Cart> UpdateAsync(Cart cart);
    Task DeleteAsync(Guid id);
    Task<CartItem?> GetCartItemAsync(Guid cartId, Guid bookId);
    Task<CartItem> AddItemAsync(CartItem cartItem);
    Task<CartItem> UpdateItemAsync(CartItem cartItem);
    Task DeleteItemAsync(Guid cartItemId);
    Task ClearCartAsync(Guid cartId);
}