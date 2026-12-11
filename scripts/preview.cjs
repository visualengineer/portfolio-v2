const { extname } = require('node:path');

module.exports = {
  server: {
    baseDir: 'dist',
    serveStaticOptions: {
      setHeaders(response, filePath) {
        if (extname(filePath).toLowerCase() === '.avif') {
          response.setHeader('Content-Type', 'image/avif');
        }
      },
    },
  },
};
