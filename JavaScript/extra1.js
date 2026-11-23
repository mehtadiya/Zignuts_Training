//Write a program to check whether a string is a palindrome. Example: "madam" → Palindrome.

function isPalindrome(str){
    let rev=str.split("").reverse().join("");
    if(rev === (str)){
        return "Pallindrome";
    }else{
        return "not";
    }
}

console.log(isPalindrome("madam"));
console.log(isPalindrome("hello"));