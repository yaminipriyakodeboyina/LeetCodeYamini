class Solution:
    def smallestSufficientTeam(self, req_skills: List[str], people: List[List[str]]) -> List[int]:


        '''

        people[i] contains list of skills of the person



        f






        '''
        
        n = len(people)
        m = len(req_skills)

        skill_id = dict()

        for i, skill in enumerate(req_skills):
            skill_id[skill] = i

        skills_mask_of_person = [0]* n

        for i in range(n):
            for skill in people[i]:
                skills_mask_of_person[i] |= 1 << skill_id[skill]

        final_mask = (1 << m) - 1
        @cache
        def dp(i, mask):
            if mask == final_mask:
                return ()
            
            if i == n:
                return None
            take  = None
            new_mask = skills_mask_of_person[i] | mask
            if new_mask != mask:
                take = dp(i+1, skills_mask_of_person[i] | mask)

            skip = dp(i+1, mask)

            if take is None:
                return skip
            take = (i,)+take
            if skip is None:
                return take

            if len(take) < len(skip):
                return take

            return skip

        return dp(0, 0)

            
        



