// index.js

// Simple example module

/**
 * Returns a greeting message.
 * @returns {string}
 */
function greet() {
  return 'Hello, World!';
}

// Export the greet function both as the module itself and as a named property
module.exports = greet;
module.exports.greet = greet;
