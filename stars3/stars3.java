class stars3 {
  public static void main(String[] args) {
    String result = "";
    for(int i = 1; i <= 10; i+=2) {
      System.out.print(result);
      for(int j = 10; j >= i; j--){
        System.out.print("*");
      }
      System.out.println();
      result+= " ";
    }
  }
}