
class Dal:
    
    @staticmethod    
    def get_engineering_high_salary_employees(collection):
        query = {"job_role.department":"Engineering","salary":{"$gt":65000}}
        projection = {"employee_id":1,"name":1,"salary":1,"_id":0}
        res = collection.find(query,projection)
        return list(res)
    
    @staticmethod
    def get_employees_by_age_and_role(collection):
        query = {"age":{"$gte":30,"$lte":45},"job_role.title":{"$in":["Engineer","Specialist"]}}
        projection = {"_id":0}
        res = collection.find(query,projection)
        return list(res)

    @staticmethod
    def get_top_seniority_employees_excluding_hr(collection):
        query = {"job_role.department":{"$ne":"HR"}}
        projection = {"_id":0}
        res = collection.find(query,projection).sort("years_at_company",-1).limit(7)
        return list(res)
    
    @staticmethod
    def get_employees_by_age_or_seniority(collection):
        query = {"$or":[{"age":{"$gt":50}},{"years_at_company":{"$lt":3}}]}
        projection = {"employee_id":1,"name":1,"age":1,"years_at_company":1,"_id":0}
        res = collection.find(query,projection)
        return list(res)

    @staticmethod
    def get_managers_excluding_departments(collection):
        query = {"job_role.title":"Manager","job_role.department":{"$nin":["Sales","Marketing"]}}
        projection = {"_id":0}
        res = collection.find(query,projection)
        return list(res)

    @staticmethod
    def get_employees_by_lastname_and_age(collection):
        query = {"age":{"$lt":35},"$or":[{"name":{"$regex":"Wright$"}},{"name":{"$regex":"Nelson$"}}]}
        projection = {"_id":0,"name":1,"age":1,"job_role.department":1}
        res = collection.find(query,projection)
        return list(res)