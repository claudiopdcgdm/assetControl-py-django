from django.db import models
from client.models import Client
from wharehouse.models import WhareHouse


class Sector(models.Model):

    STATION_CHOICES = [
        ('n/a', 'N/A'),
        ('a', 'A'),
        ('b', 'B'),
        ('c', 'C'),
        ('d', 'D'),
        ('e', 'E'),
        ('f', 'F'),
        ('g', 'G'),
        ('h', 'H'),
        ('i', 'I'),
        ('j', 'J'),
        ('k', 'K'),
        ('l', 'L'),
        ('m', 'M'),
        ('n', 'N'),
        ('o', 'O'),
        ('p', 'P'),
        ('q', 'Q'),
        ('r', 'R'),
        ('s', 'S'),
        ('t', 'T'),
        ('u', 'U'),
        ('v', 'V'),
        ('w', 'W'),
        ('x', 'X'),
        ('y', 'Y'),
        ('z', 'Z'),
    ]
    NUMBER_CHOICES = [
        ('n/a', 'N/A'),
        ('0', '0'),
        ('1', '1'),
        ('2', '2'),
        ('3', '3'),
        ('4', '4'),
        ('5', '5'),
        ('6', '6'),
        ('7', '7'),
        ('8', '8'),
        ('9', '9'),
        ('10', '10'),
        ('11', '11'),
        ('12', '12'),
        ('13', '13'),
        ('14', '14'),
        ('15', '15'),
        ('16', '16'),
        ('17', '17'),
        ('18', '18'),
        ('19', '19'),
        ('20', '20'),
        ('21', '21'),
        ('22', '22'),
        ('23', '23'),
        ('24', '24'),
        ('25', '25'),
        ('26', '26'),
        ('27', '27'),
        ('28', '28'),
        ('29', '29'),
        ('30', '30'),
        ('31', '31'),
        ('32', '32'),
        ('33', '33'),
        ('34', '34'),
        ('35', '35'),
        ('36', '36'),
        ('37', '37'),
        ('38', '38'),
        ('39', '39'),
        ('40', '40'),
        ('41', '41'),
        ('42', '42'),
        ('43', '43'),
        ('44', '44'),
        ('45', '45'),
        ('46', '46'),
        ('47', '47'),
        ('48', '48'),
        ('49', '49'),
        ('50', '50'),
        ('51', '51'),
        ('52', '52'),
        ('53', '53'),
        ('54', '54'),
        ('55', '55'),
        ('56', '56'),
        ('57', '57'),
        ('58', '58'),
        ('59', '59'),
        ('60', '60'),
        ('61', '61'),
        ('62', '62'),
        ('63', '63'),
        ('64', '64'),
        ('65', '65'),
        ('66', '66'),
        ('67', '67'),
        ('68', '68'),
        ('69', '69'),
        ('70', '70'),
        ('71', '71'),
        ('72', '72'),
        ('73', '73'),
        ('74', '74'),
        ('75', '75'),
        ('76', '76'),
        ('77', '77'),
        ('78', '78'),
        ('79', '79'),
        ('80', '80'),
        ('81', '81'),
        ('82', '82'),
        ('83', '83'),
        ('84', '84'),
        ('85', '85'),
        ('86', '86'),
        ('87', '87'),
        ('88', '88'),
        ('89', '89'),
        ('90', '90'),
        ('91', '91'),
        ('92', '92'),
        ('93', '93'),
        ('94', '94'),
        ('95', '95'),
        ('96', '96'),
        ('97', '97'),
        ('98', '98'),
        ('99', '99'),
        ('100', '100'),
    ]

    wharehouse = models.ForeignKey(
        WhareHouse,
        on_delete=models.PROTECT,
        related_name='sectors',
        null=False,
        blank=False
    )

    sector_name = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        
    )
    
    internal_address = models.CharField(
        max_length=50,
        null=False,
        blank=False,
        unique=True
    )

    floor = models.CharField(
        max_length=5,
        choices=NUMBER_CHOICES,
        null=False,
        blank=False,
        default='-1'
    )

    # Estação de trabalho(A,B,C,D)
    station = models.CharField(
        max_length=5,
        choices=STATION_CHOICES,
        null=False,
        blank=False,
        default='a'
    )

    client = models.ForeignKey(
        Client,
        on_delete=models.PROTECT,
        related_name='clients',
        null=False,
        blank=False
    )

    description = models.CharField(
        max_length=50,
        null=True,
        blank=True,
    )
    #  # posto de trabalho (P1,P2,...)
    post_work = models.CharField(
        max_length=3,
        choices=NUMBER_CHOICES,
        null=False,
        blank=False,
        default='-1'
    )
    
    isActive = models.BooleanField(default=True)
    create_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.sector_name} - {self.internal_address}"

    class Meta:
        db_table = 'tb_sector'
        verbose_name = 'sector'
        verbose_name_plural = 'sectors'
