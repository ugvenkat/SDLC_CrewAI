using System.Threading.Tasks;
using BookstoreAPI.Domain.Entities;
using BookstoreAPI.Domain.ValueObjects;

namespace BookstoreAPI.Domain.Repositories
{
    public interface IUserRepository : IRepository<User>
    {
        Task<User> GetByEmailAsync(Email email);
        Task<bool> EmailExistsAsync(Email email);
    }
}