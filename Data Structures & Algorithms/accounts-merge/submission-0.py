class Solution:

    def dfs(self, email_mapping, email, visited, temp):

        if email in visited:
            return
        visited.add(email)
        temp.append(email)

        if email in email_mapping:
            for j in email_mapping[email]:
                self.dfs(email_mapping, j,visited, temp)


    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        name_mapping = {}
        email_mapping = {}

        for account in accounts:
            name = account[0]
            first_email = account[1]
            # name_mapping[first_email]=name
            for email in account[1:]:   
                name_mapping[email]=name

                if first_email not in email_mapping:
                    email_mapping[first_email]=[email]
                else:
                    email_mapping[first_email].append(email)

                if email not in email_mapping:
                    email_mapping[email]=[first_email]
                else:
                    email_mapping[email].append(first_email)

        # print(email_mapping)
        

        visited = set()
        
        ans = []
        for i,j in name_mapping.items():
            name = j
            if i not in visited:
                temp = []
                self.dfs(email_mapping, i, visited, temp)
                temp.sort()
                temp_final = [name]
                temp_final.extend(temp)
                ans.append(temp_final)

        return ans

                
