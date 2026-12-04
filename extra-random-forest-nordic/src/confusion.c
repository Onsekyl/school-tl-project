#include <zephyr/kernel.h>
#include <math.h>
#include "confusion.h"
#include "adc.h"
#include "avgpoints.h"
#include "random_forest_model.h"

/* 
  K-means algorithm should provide 6 center points with
  3 values x,y,z. Let's test measurement system with known
  center points. I.e. x,y,z are supposed to have only values
  1 = down and 2 = up
  
  CP matrix is thus the 6 center points got from K-means algoritm
  teaching process. This should actually come from include file like
  #include "KmeansCenterPoints.h"
  
  And measurements matrix is just fake matrix for testing purpose
  actual measurements are taken from ADC when accelerator is connected.
*/ 

// int CP[6][3]={
// 	                     {1,0,0},
// 						 {2,0,0},
// 						 {0,1,0},
// 						 {0,2,0},
// 						 {0,0,1},
// 						 {0,0,2}
// };

// int measurements[6][3]={
// 	                     {1,0,0},
// 						 {2,0,0},
// 						 {0,1,0},
// 						 {0,2,0},
// 						 {0,0,1},
// 						 {0,0,2}
// };

int CM[6][6]= {0};



void printConfusionMatrix(void)
{
	printk("Confusion matrix = \n");
	printk("   cp1 cp2 cp3 cp4 cp5 cp6\n");
	for(int i = 0;i<6;i++)
	{
		printk("cp%d %d   %d   %d   %d   %d   %d\n",i+1,CM[i][0],CM[i][1],CM[i][2],CM[i][3],CM[i][4],CM[i][5]);
	}
}

void makeHundredFakeClassifications(void)
{
   /*******************************************
   Jos ja toivottavasti kun teet toteutuksen paloissa eli varmistat ensin,
   että etäisyyden laskenta 6 keskipisteeseen toimii ja osaat valita 6 etäisyydestä
   voittajaksi sen lyhyimmän etäisyyden, niin silloin voit käyttää tätä aliohjelmaa
   varmistaaksesi, että etäisuuden laskenta ja luokittelu toimii varmasti tunnetulla
   itse keksimälläsi sensoridatalla ja itse keksimilläsi keskipisteillä.
   *******************************************/
   printk("Make your own implementation for this function if you need this\n");
}

void makeHundredClassifications(int direction)
{
   for (int i = 0; i < 100; i++)
   {
      makeOneClassificationAndUpdateConfusionMatrix(direction);
   }
}

void makeOneClassificationAndUpdateConfusionMatrix(int direction)
{
   /**************************************
   Tee toteutus tälle ja voit tietysti muuttaa tämän aliohjelman sellaiseksi,
   että se tekee esim 100 kpl mittauksia tai sitten niin, että tätä funktiota
   kutsutaan 100 kertaa yhden mittauksen ja sen luokittelun tekemiseksi.
   **************************************/
   // printk("Make your own implementation for this function if you need this\n");

   struct Measurement m = readADCValue();
   printk("%d, %d, %d\n", m.x, m.y, m.z);
   double xyz[] = {m.x, m.y, m.z};
   uint16_t winnerIndex = rf_predict(xyz);
   // printk("%d\n", winnerIndex);
   CM[direction][winnerIndex] += 1;
}

int calculateDistanceToAllCentrePointsAndSelectWinner(int x,int y,int z)
{
   /***************************************
   Tämän aliohjelma ottaa yhden kiihtyvyysanturin mittauksen x,y,z,
   laskee etäisyyden kaikkiin 6 K-means keskipisteisiin ja valitsee
   sen keskipisteen, jonka etäisyys mittaustulokseen on lyhyin.
   ***************************************/
   
   // printk("Make your own implementation for this function if you need this\n");

   uint16_t minDist;
   uint16_t minIndex;

   for (int i = 0; i < 6; i++)
   {
      uint16_t distX = pow(x - CP[i][0], 2);
      uint16_t distY = pow(y - CP[i][1], 2);
      uint16_t distZ = pow(z - CP[i][2], 2);
      uint16_t dist = sqrt(distX + distY + distZ);

      if (i == 0 || dist < minDist)
      {
         minDist = dist;
         minIndex = i;
      }
   }

   printk("CP %d won measurement with a distance of: %d\n", minIndex+1, minDist);
   printk("Measurement: %d, %d, %d - CP: %d, %d, %d\n", x, y, z, CP[minIndex][0], CP[minIndex][1], CP[minIndex][2]);

   return minIndex;
}

void resetConfusionMatrix(void)
{
	for(int i=0;i<6;i++)
	{ 
		for(int j = 0;j<6;j++)
		{
			CM[i][j]=0;
		}
	}
}

