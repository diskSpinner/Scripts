#include <stdio.h>
#include <math.h>

int main(void) {
    // Print the source code of this file
    FILE *file = fopen("selfprinting.c", "r");
    if (file == NULL) {
        perror("Failed to open file");
        return 1;
    }

    char ch;
    while ((ch = fgetc(file)) != EOF) {
        putchar(ch);
    }

    fclose(file);
    return 0;
}