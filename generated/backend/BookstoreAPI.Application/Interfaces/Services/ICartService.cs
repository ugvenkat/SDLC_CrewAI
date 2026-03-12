using BookstoreAPI.Application.DTOs.Cart;

namespace BookstoreAPI.Application.Interfaces.Services;

public interface ICartService
{
    Task<CartDto> GetCartByUserIdAsync(Guid userId);
    Task<CartDto> AddToCartAsync(Guid userId, AddToCartDto addToCartDto);
    Task<CartDto> UpdateCartItemAsync(Guid userId, Guid cartItemId, UpdateCartItemDto updateCartItemDto);
    Task<bool> RemoveFromCartAsync(Guid userId, Guid cartItemId);
    Task<bool> ClearCartAsync(Guid userId);
    Task<int> GetCartItemCountAsync(Guid userId);
}