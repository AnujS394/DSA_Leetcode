


int main(){
    string s;cin>>s;
    unordered_map<char,int> mp;
    for(int i=0;i<s.length();i++){
        mp[s[i]]++;
    }
    for(int i=0;i<s.length();i++){
        if(mp[s[i]]==1){
            //fre ==1
            cout<<i<<endl;
            return 0;
        }
    }
}

#another in python 


s = input()          # leetcode
mp = Counter(s)

for i in range(len(s)):
    if mp[s[i]] == 1:
        print(i)
        break

#three in python 

s = input()

mp = {}

for ch in s:
    if ch in mp:
        mp[ch] += 1
    else:
        mp[ch] = 1

for i in range(len(s)):
    if mp[s[i]] == 1:
        print(i)
        break