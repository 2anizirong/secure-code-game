// Example of underflow vulnerability in JS
var a = 10000000000000000; // 16 zeroes (1e16), try with 15 zeroes ;)
var b = 2;
var c = 1;

console.log(a + b - c - a);

// 기댓값: 1
// 결괏값: 0