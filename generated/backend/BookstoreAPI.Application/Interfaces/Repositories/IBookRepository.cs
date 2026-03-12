using BookstoreAPI.Application.DTOs.Books;
using BookstoreAPI.Application.DTOs.Common;
using BookstoreAPI.Domain.Entities;

namespace BookstoreAPI.Application.Interfaces.Repositories;

public interface IBookRepository
{
    Task<Book?> GetByIdAsync(Guid id);
    Task<Book?> GetByISBNAsync(string isbn);
    Task<List<Book>> GetAllAsync();
    Task<PagedResultDto<Book>> SearchAsync(BookSearchDto searchDto);
    Task<Book> CreateAsync(Book book);
    Task<Book> UpdateAsync(Book book);
    Task DeleteAsync(Guid id);
    Task<bool> ExistsAsync(Guid id);
    Task<bool> ISBNExistsAsync(string isbn);
    Task UpdateStockAsync(Guid bookId, int quantity);
    Task<List<Book>> GetByIdsAsync(List<Guid> ids);
}