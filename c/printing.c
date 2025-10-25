#include <stdio.h>

int main(void) {
    // Basic text
    printf("Hello, world!\n");

    // Printing values with format specifiers
    int i = 42;
    double d = 3.14159;
    const char *s = "A string";

    printf("Integer: %d\n", i);
    printf("Unsigned: %u\n", (unsigned)i);
    printf("Hex: 0x%x\n", i);
    printf("Float: %.4f\n", d);
    printf("String: %s\n", s);

    // Shorter helpers
    puts("Using puts() adds a newline automatically.");
    putchar('A');
    putchar('\n');

    // Print to stderr
    fprintf(stderr, "This goes to stderr: code=%d\n", i);

    return 0;
}