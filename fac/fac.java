/*
   Use nested loops to find factors of numbers
   between 2 and 100.
*/
class fac {
  public static void main(String[] args) {
  int count = 0;
  int i = 2;
    while (count!=9){
      i++;
      count=0;
      System.out.println("Factors of " + i + ": ");
      for(int j = 1; j <= i; j++)
        if((i%j) == 0) {
          System.out.println(j + " ");
          count++; 
        }
    }
  }
}
