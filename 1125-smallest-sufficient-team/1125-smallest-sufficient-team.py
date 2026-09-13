class Solution:
    def smallestSufficientTeam(self, req_skills: List[str], people: List[List[str]]) -> List[int]:


        '''

        people[i] contains list of skills of the person

        '''

        m = len(req_skills)

        n = len(people)

        skill_id = dict()
        
        for i, skill in enumerate(req_skills):
            skill_id[skill] = i

        final_mask = (1 << m)-1

        person_mask = [0]*n

        for i,person_skills in enumerate(people):
            for skill in person_skills:
                person_mask[i] |= 1 << skill_id[skill]
   
        @cache
        def dp(i, mask):
            
            if mask == final_mask:
                return ()

            if i == n:
                return None

            # take
            take = None
            new_mask = mask | person_mask[i]
            if new_mask != mask:
                take = dp(i+1, new_mask)
            if take is not None:
                take = (i,) + take
            # skip
            skip = dp(i+1, mask)

            if take is None:
                return skip

            if skip is None:
                return take

            if len(take) < len(skip):
                return take
            return skip

            



        return list(dp(0, 0))
 



















        
        # n = len(people)
        # m = len(req_skills)

        # skill_id = dict()

        # for i, skill in enumerate(req_skills):
        #     skill_id[skill] = i

        # skills_mask_of_person = [0]* n

        # for i in range(n):
        #     for skill in people[i]:
        #         skills_mask_of_person[i] |= 1 << skill_id[skill]

        # final_mask = (1 << m) - 1
        # @cache
        # def dp(i, mask):
        #     if mask == final_mask:
        #         return ()
            
        #     if i == n:
        #         return None
        #     take  = None
        #     new_mask = skills_mask_of_person[i] | mask
        #     if new_mask != mask:
        #         take = dp(i+1, skills_mask_of_person[i] | mask)

        #     skip = dp(i+1, mask)

        #     if take is None:
        #         return skip
        #     take = (i,)+take
        #     if skip is None:
        #         return take

        #     if len(take) < len(skip):
        #         return take

        #     return skip

        # return list(dp(0, 0))


        

            
        



