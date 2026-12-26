from decorator_user import SqlRepository, InMemoryRepository

def test_get_user():
    sql_repo = SqlRepository()
    cache_repo = InMemoryRepository(repo=sql_repo)
    
    user1 = cache_repo.get_user(id="1")
    user2 = cache_repo.get_user(id="1")
    
    user1.get_id()
    user2.get_id()
    

if __name__ == "__main__":
    test_get_user()