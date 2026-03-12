using System;
using System.Collections.Generic;
using System.Threading.Tasks;
using BookstoreAPI.Domain.Entities;
using BookstoreAPI.Domain.Enums;

namespace BookstoreAPI.Domain.Repositories
{
    public interface IReturnRequestRepository : IRepository<ReturnRequest>
    {
        Task<IEnumerable<ReturnRequest>> GetByUserIdAsync(Guid userId);
        Task<IEnumerable<ReturnRequest>> GetByStatusAsync(ReturnStatus status);
        Task<ReturnRequest> GetByOrderIdAsync(Guid orderId);
    }
}