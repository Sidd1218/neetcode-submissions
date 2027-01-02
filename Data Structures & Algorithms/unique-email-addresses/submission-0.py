class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        unique_mails = set()
        for i in range(len(emails)):
            local, domain = emails[i].split('@')
            local = local.split("+")[0]
            local = local.replace(".", "")
            unique_mails.add((local,domain))
        return len(unique_mails)
