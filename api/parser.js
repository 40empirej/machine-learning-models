const fs = require('fs');
const path = require('path');
const csv = require('csv-parser');

class Parser {
    constructor(filePath) {
        this.filePath = path.resolve(__dirname, filePath);
    }

    parseCSV() {
        return new Promise((resolve, reject) => {
            const results = [];
            fs.createReadStream(this.filePath)
                .pipe(csv())
                .on('data', (data) => results.push(data))
                .on('end', () => resolve(results))
                .on('error', (error) => reject(error));
        });
    }

    static validateFileExtension(filePath) {
        const validExtensions = ['.csv'];
        const ext = path.extname(filePath).toLowerCase();
        return validExtensions.includes(ext);
    }
}

module.exports = Parser;