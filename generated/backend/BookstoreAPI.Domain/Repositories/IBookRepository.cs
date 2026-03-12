using System.Collections.Generic;
using System.Threading.Tasks;
using BookstoreAPI.Domain.Entities;
using BookstoreAPI.Domain.ValueObjects;

namespace BookstoreAPI.Domain.Repositories
{
    public interface IBookRepository : IRepository<Book>
    {
        Task<Book> GetByISBNAsync(ISBN isbn);
        Task<IEnumerable<Book>> SearchAsync(string searchTerm);
        Task<IEnumerable<Book>> GetByAuthorAsync(string author);
        Task<IEnumerable<Book>> GetByPublisherAsync(string publisher);
        Task<IEnumerable<Book>> GetByCategoryAsync(string category);
        Task<IEnumerable<Book>> GetLowStockBooksAsync(int threshold = 10);
    }
}