using BookstoreAPI.Application.DTOs.Books;
using BookstoreAPI.Application.DTOs.Common;

namespace BookstoreAPI.Application.Interfaces.Services;

public interface IBookService
{
    Task<BookDto> GetByIdAsync(Guid id);
    Task<BookDto?> GetByISBNAsync(string isbn);
    Task<List<BookDto>> GetAllAsync();
    Task<PagedResultDto<BookDto>> SearchAsync(BookSearchDto searchDto);
    Task<BookDto> CreateAsync(CreateBookDto createBookDto);
    Task<BookDto> UpdateAsync(Guid id, UpdateBookDto updateBookDto);
    Task<bool> DeleteAsync(Guid id);
    Task<bool> UpdateStockAsync(Guid bookId, int quantity);
    Task<List<BookDto>> GetByIdsAsync(List<Guid> ids);
}