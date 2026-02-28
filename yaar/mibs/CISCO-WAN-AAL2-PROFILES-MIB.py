# SNMP MIB module (CISCO-WAN-AAL2-PROFILES-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-AAL2-PROFILES-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:17:59 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoWanAal2ProfilesMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 17)
)
if mibBuilder.loadTexts:
    ciscoWanAal2ProfilesMIB.setRevisions(
        ("2005-09-01 00:00",
         "2004-04-09 00:00",
         "2003-10-10 00:00",
         "2003-08-14 00:00",
         "2003-05-23 00:00",
         "2001-09-10 00:00",
         "2001-08-24 15:00",
         "2001-01-19 15:00")
    )
if mibBuilder.loadTexts:
    ciscoWanAal2ProfilesMIB.setLastUpdated("200509010000Z")
if mibBuilder.loadTexts:
    ciscoWanAal2ProfilesMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanAal2ProfilesMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-vism@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanAal2ProfilesMIB.setDescription("The MIB module for configuring AAL2 profile elements. This table will be used in AAL2 switching and trunking applications.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoWanAal2ProfilesMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWanAal2ProfilesMIBObjects = _CiscoWanAal2ProfilesMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 1)
)
_Aal2ProfilesGrp_ObjectIdentity = ObjectIdentity
aal2ProfilesGrp = _Aal2ProfilesGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 1, 1)
)
_Aal2ProfilesGrpTable_Object = MibTable
aal2ProfilesGrpTable = _Aal2ProfilesGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 1, 1, 1)
)
if mibBuilder.loadTexts:
    aal2ProfilesGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    aal2ProfilesGrpTable.setDescription("This table contains configuration information about various profiles elements (packetization period, voice activity detection, voice codec, preference and voice band data codec) used in switched AAL2 PVC(Permanent Virtual Circuit) voice calls. ")
_Aal2ProfilesGrpEntry_Object = MibTableRow
aal2ProfilesGrpEntry = _Aal2ProfilesGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 1, 1, 1, 1)
)
aal2ProfilesGrpEntry.setIndexNames(
    (0, "CISCO-WAN-AAL2-PROFILES-MIB", "aal2ProfileType"),
    (0, "CISCO-WAN-AAL2-PROFILES-MIB", "aal2ProfileNumber"),
)
if mibBuilder.loadTexts:
    aal2ProfilesGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    aal2ProfilesGrpEntry.setDescription("An entry in the vismAal2ProfilesGrpTable. All the entries in this table are implicitly created when the card comes up. ")


class _Aal2ProfileType_Type(Integer32):
    """Custom type aal2ProfileType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              3)
        )
    )
    namedValues = NamedValues(
        *(("itu", 1),
          ("custom", 3))
    )


_Aal2ProfileType_Type.__name__ = "Integer32"
_Aal2ProfileType_Object = MibTableColumn
aal2ProfileType = _Aal2ProfileType_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 1, 1, 1, 1, 1),
    _Aal2ProfileType_Type()
)
aal2ProfileType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    aal2ProfileType.setStatus("current")
if mibBuilder.loadTexts:
    aal2ProfileType.setDescription(" This object serves as the first index into this table. Only the following combination of aal2ProfileType and aal2ProfileNumber will be found in the table. first entry containing itu 1 second containing itu 2 third containing itu 3 fourth containing itu 7 fifth containing itu 8 sixth containing itu 12 seventh containing custom 100 eighth containing custom 101 ninth containing custom 110. tenth containing custom 200 eleventh containing custom 201 twelveth containing custom 210 ")


class _Aal2ProfileNumber_Type(Integer32):
    """Custom type aal2ProfileNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              7,
              8,
              12,
              100,
              101,
              110,
              200,
              201,
              210)
        )
    )
    namedValues = NamedValues(
        *(("one", 1),
          ("two", 2),
          ("three", 3),
          ("seven", 7),
          ("eight", 8),
          ("twelve", 12),
          ("oneHundred", 100),
          ("oneHundredOne", 101),
          ("oneHundredTen", 110),
          ("twoHundred", 200),
          ("twoHundredOne", 201),
          ("twoHundredTen", 210))
    )


_Aal2ProfileNumber_Type.__name__ = "Integer32"
_Aal2ProfileNumber_Object = MibTableColumn
aal2ProfileNumber = _Aal2ProfileNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 1, 1, 1, 1, 2),
    _Aal2ProfileNumber_Type()
)
aal2ProfileNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    aal2ProfileNumber.setStatus("current")
if mibBuilder.loadTexts:
    aal2ProfileNumber.setDescription("This object serves as the second index into this table. The pre-defined ITU aal2ProfileNumber are specify in ITU-T I.366.2 standard. 'one' - G.711u/G.711a(No SID - Silence insertion descriptor) based on T1/E1 card type. 'two' - G.711u/G.711a(SID Generic) based on T1/E1 card type. 'three' - G.726-40 kbps(SID Generic), G.726-32 kbps(SID Generic), G.726-24 kbps(SID Generic), G.726-16 kbps(SID Generic), G.711u/G.711a(SID Generic). 'seven' - G.729ab(SID G729)/G.729a(No SID), G.711u/G.711a(No SID). 'eight' - G.729ab(SID G729)/G.729a(No SID), G.711u/G.711a(No SID), G.726-32 kbps(No SID). 'twelve'- G.723AH(SID G723), G.723H(No SID), G.723AL (SID G723), G.723L(No SID). 'oneHundred'(custom 100) - G.726-32 kbps(SID Generic), G.711u/G.711a(SID Generic). 'oneHundredOne'(custom 101) - G.729ab(SID G729)/G.729a (No SID), G.726-32 kbps(No SID), G.711u/G.711a(No SID) 'oneHundredTen'(custom 110) - G.729ab(SID G729)/G.729a (No SID), G.726-32 kbps(SID Generic), G.711u/G.711a(SID Generic). 'twoHundred'(custom 200) - clearChannel. 'twoHundredOne'(custom 201) - Lossless. 'twoHundredTen'(custom 210) - G.729ab(SID G729)/G.729a (No SID), G.726-32 kbps(No SID), G.711u/G.711a(No SID), clearChannel. ")


class _Aal2ProfilePreference_Type(Integer32):
    """Custom type aal2ProfilePreference based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Aal2ProfilePreference_Type.__name__ = "Integer32"
_Aal2ProfilePreference_Object = MibTableColumn
aal2ProfilePreference = _Aal2ProfilePreference_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 1, 1, 1, 1, 3),
    _Aal2ProfilePreference_Type()
)
aal2ProfilePreference.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    aal2ProfilePreference.setStatus("current")
if mibBuilder.loadTexts:
    aal2ProfilePreference.setDescription(" This object is used to configure the preference of one profile over another. A profile with a preference of zero (0) means that this profile element will not be used. A non-zero value with a lower number has a higher preference. The range of writable values is limited to the number of profiles, which means the number of rows in this table. If two or more entries has the same preference number then the first entry in the table will be used. The default preference for each profile will be as follows : itu 3 = 1 itu 7 = 2 itu 2 = 3 itu 1 = 4 itu 8 = 5 custom 100 = 6 custom 101 = 7 custom 110 = 8 custom 200 = 9 itu 12 = 10 custom 201 = 11 custom 210 = 12 ")


class _Aal2ProfileVoiceCodec_Type(Integer32):
    """Custom type aal2ProfileVoiceCodec based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              11,
              12,
              13,
              14,
              15)
        )
    )
    namedValues = NamedValues(
        *(("g711u", 1),
          ("g711a", 2),
          ("g726r32000", 3),
          ("g729a", 4),
          ("g729ab", 5),
          ("clearChannel", 6),
          ("g726r16000", 7),
          ("g726r24000", 8),
          ("g726r40000", 9),
          ("g723h", 11),
          ("g723ah", 12),
          ("g723l", 13),
          ("g723al", 14),
          ("lossless", 15))
    )


_Aal2ProfileVoiceCodec_Type.__name__ = "Integer32"
_Aal2ProfileVoiceCodec_Object = MibTableColumn
aal2ProfileVoiceCodec = _Aal2ProfileVoiceCodec_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 1, 1, 1, 1, 4),
    _Aal2ProfileVoiceCodec_Type()
)
aal2ProfileVoiceCodec.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    aal2ProfileVoiceCodec.setStatus("current")
if mibBuilder.loadTexts:
    aal2ProfileVoiceCodec.setDescription(" This object determines the codecs to be used in this profile. Validation will be done before setting this object based on the current template used in the card. The default value of this object depends upon the profile for itu 1 = G.711u/G.711a based on T1/E1 card type itu 2 = G.711u/G.711a based on T1/E1 card type itu 3 = G.726 at rate 32 kbps itu 7 = G.729ab itu 8 = G.729ab custom 100 = G.726 at rate 32 kbps custom 101 = G.729ab custom 110 = G.729ab custom 200 = clearChannel itu 12 = G.723 family custom 201 = Lossless custom 210 = G.729a 'g711u' stands for G.711u 'g711a' stands for G.711a 'g726r32000' stands for G.726 at rate 32 kbps 'g729a' stands for G.729a 'g729ab' stands for G.729ab 'g726r16000' stands for G.726 at rate 16 kbps 'g726r24000' stands for G.726 at rate 24 kbps 'g726r40000' stands for G.726 at rate 40 kbps 'g723h' stands for G.723.1-H 'g723l' stands for G.723.1-L 'g723ah' stands for G.723.1a-H 'g723al' stands for G.723.1a-L 'lossless' stands for Lossless ")


class _Aal2ProfileVoicePktPeriod_Type(Integer32):
    """Custom type aal2ProfileVoicePktPeriod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(5,
              10,
              20,
              30,
              40)
        )
    )
    namedValues = NamedValues(
        *(("five", 5),
          ("ten", 10),
          ("twenty", 20),
          ("thirty", 30),
          ("fourty", 40))
    )


_Aal2ProfileVoicePktPeriod_Type.__name__ = "Integer32"
_Aal2ProfileVoicePktPeriod_Object = MibTableColumn
aal2ProfileVoicePktPeriod = _Aal2ProfileVoicePktPeriod_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 1, 1, 1, 1, 5),
    _Aal2ProfileVoicePktPeriod_Type()
)
aal2ProfileVoicePktPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    aal2ProfileVoicePktPeriod.setStatus("current")
if mibBuilder.loadTexts:
    aal2ProfileVoicePktPeriod.setUnits("milli seconds")
if mibBuilder.loadTexts:
    aal2ProfileVoicePktPeriod.setDescription(" This object is used to configure the packetization period in millisecs for a given codec. The default value of this object depends upon the profile for itu 1 = 5 (Applicable value is only 5) itu 2 = 5 (Applicable value is only 5) itu 3 = 5 (Applicable value is only 5) itu 7 = 10 (Applicable values are 5 & 10) itu 8 = 10 (Applicable values are 5 & 10) itu 12 = 30 (Applicable value is only 30) custom 100 = 10 (Applicable values are 5 & 10) custom 101 = 10 (Applicable values are 5 & 10) custom 110 = 30 (Applicable values are 5,10 & 30) custom 200 = 5 (Applicable value is only 5) custom 201 = 5 (Applicable value is only 5) custom 210 = 20 (Applicable value are only 5, 10 & 20) ")


class _Aal2ProfileVoiceVAD_Type(Integer32):
    """Custom type aal2ProfileVoiceVAD based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("off", 1),
          ("on", 2),
          ("sidGenric", 3),
          ("sid729", 4),
          ("sid723", 5))
    )


_Aal2ProfileVoiceVAD_Type.__name__ = "Integer32"
_Aal2ProfileVoiceVAD_Object = MibTableColumn
aal2ProfileVoiceVAD = _Aal2ProfileVoiceVAD_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 1, 1, 1, 1, 6),
    _Aal2ProfileVoiceVAD_Type()
)
aal2ProfileVoiceVAD.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    aal2ProfileVoiceVAD.setStatus("current")
if mibBuilder.loadTexts:
    aal2ProfileVoiceVAD.setDescription("This object defines whether or not the VAD (Voice Activity Detection) has to be applied or not when the current profile is chosen. Upon detection of silence based on the configuration in this object either generic SID packet as specified in I.366.2 standards or SID 729 packet will be sent to the other end. The default value of this object depends on the profile: itu 1 = on - silence suppression enabled with no SID itu 2 = sidGeneric itu 3 = sidGeneric itu 7 = sid729 itu 8 = sid729 itu 12 = sid723 custom 100 = sidGeneric custom 101 = sid729 custom 110 = sid729 custom 200 = off - silence suppression disabled with no SID. custom 201 = off - silence suppression disabled with no SID. custom 210 = off - silence suppression disabled with no SID. ")


class _Aal2ProfileVBDCodec_Type(Integer32):
    """Custom type aal2ProfileVBDCodec based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              6,
              7,
              8,
              9,
              11,
              13,
              15)
        )
    )
    namedValues = NamedValues(
        *(("g711u", 1),
          ("g711a", 2),
          ("g726r32000", 3),
          ("clearChannel", 6),
          ("g726r16000", 7),
          ("g726r24000", 8),
          ("g726r40000", 9),
          ("g723h", 11),
          ("g723l", 13),
          ("lossless", 15))
    )


_Aal2ProfileVBDCodec_Type.__name__ = "Integer32"
_Aal2ProfileVBDCodec_Object = MibTableColumn
aal2ProfileVBDCodec = _Aal2ProfileVBDCodec_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 1, 1, 1, 1, 7),
    _Aal2ProfileVBDCodec_Type()
)
aal2ProfileVBDCodec.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    aal2ProfileVBDCodec.setStatus("current")
if mibBuilder.loadTexts:
    aal2ProfileVBDCodec.setDescription(" This object determines the voice band data (VBD) codecs to be used when upspeed happens. The default value of this object depends upon the profile for itu 1 G.711u/G.711a based on T1/E1 card type itu 2 G.711u/G.711a based on T1/E1 card type itu 3 G.711u/G.711a based on T1/E1 card type itu 7 G.711u/G.711a based on T1/E1 card type itu 8 G.711u/G.711a based on T1/E1 card type itu 12 G.723.1-H custom 100 G.711u/G.711a based on T1/E1 card type custom 101 G.711u/G.711a based on T1/E1 card type custom 110 G.711u/G.711a based on T1/E1 card type custom 200 clearChannel custom 201 Lossless custom 210 G.711u/G.711a based on T1/E1 card type ")


class _Aal2ProfileVBDPktPeriod_Type(Integer32):
    """Custom type aal2ProfileVBDPktPeriod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(5,
              10,
              30)
        )
    )
    namedValues = NamedValues(
        *(("five", 5),
          ("ten", 10),
          ("thirty", 30))
    )


_Aal2ProfileVBDPktPeriod_Type.__name__ = "Integer32"
_Aal2ProfileVBDPktPeriod_Object = MibTableColumn
aal2ProfileVBDPktPeriod = _Aal2ProfileVBDPktPeriod_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 1, 1, 1, 1, 8),
    _Aal2ProfileVBDPktPeriod_Type()
)
aal2ProfileVBDPktPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    aal2ProfileVBDPktPeriod.setStatus("current")
if mibBuilder.loadTexts:
    aal2ProfileVBDPktPeriod.setUnits("milli seconds")
if mibBuilder.loadTexts:
    aal2ProfileVBDPktPeriod.setDescription(" This object is used to configure the packetization period in millisecs for a given VBD codec. The default value of this object depends on the profile for itu 1 = 5 itu 2 = 5 itu 3 = 5 itu 7 = 5 itu 8 = 5 itu 12 = 30 custom 100 = 5 custom 101 = 5 custom 110 = 5 custom 200 = 5 custom 201 = 5 custom 210 = 5 ")
_Aal2ProfileMIBConformance_ObjectIdentity = ObjectIdentity
aal2ProfileMIBConformance = _Aal2ProfileMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 2)
)
_Aal2ProfileMIBCompliances_ObjectIdentity = ObjectIdentity
aal2ProfileMIBCompliances = _Aal2ProfileMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 2, 1)
)
_Aal2ProfileMIBGroups_ObjectIdentity = ObjectIdentity
aal2ProfileMIBGroups = _Aal2ProfileMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 2, 2)
)

# Managed Objects groups

aal2ProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 2, 2, 1)
)
aal2ProfileGroup.setObjects(
      *(("CISCO-WAN-AAL2-PROFILES-MIB", "aal2ProfilePreference"),
        ("CISCO-WAN-AAL2-PROFILES-MIB", "aal2ProfileVoiceCodec"),
        ("CISCO-WAN-AAL2-PROFILES-MIB", "aal2ProfileVoicePktPeriod"),
        ("CISCO-WAN-AAL2-PROFILES-MIB", "aal2ProfileVoiceVAD"),
        ("CISCO-WAN-AAL2-PROFILES-MIB", "aal2ProfileVBDCodec"),
        ("CISCO-WAN-AAL2-PROFILES-MIB", "aal2ProfileVBDPktPeriod"))
)
if mibBuilder.loadTexts:
    aal2ProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    aal2ProfileGroup.setDescription("This group contains objects related to configuration of AAL2 profiles. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

aal2ProfileMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 17, 2, 1, 1)
)
aal2ProfileMIBCompliance.setObjects(
    ("CISCO-WAN-AAL2-PROFILES-MIB", "aal2ProfileGroup")
)
if mibBuilder.loadTexts:
    aal2ProfileMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    aal2ProfileMIBCompliance.setDescription(" The compliance statement for AAL2 profile group which implement this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-AAL2-PROFILES-MIB",
    **{"ciscoWanAal2ProfilesMIB": ciscoWanAal2ProfilesMIB,
       "ciscoWanAal2ProfilesMIBObjects": ciscoWanAal2ProfilesMIBObjects,
       "aal2ProfilesGrp": aal2ProfilesGrp,
       "aal2ProfilesGrpTable": aal2ProfilesGrpTable,
       "aal2ProfilesGrpEntry": aal2ProfilesGrpEntry,
       "aal2ProfileType": aal2ProfileType,
       "aal2ProfileNumber": aal2ProfileNumber,
       "aal2ProfilePreference": aal2ProfilePreference,
       "aal2ProfileVoiceCodec": aal2ProfileVoiceCodec,
       "aal2ProfileVoicePktPeriod": aal2ProfileVoicePktPeriod,
       "aal2ProfileVoiceVAD": aal2ProfileVoiceVAD,
       "aal2ProfileVBDCodec": aal2ProfileVBDCodec,
       "aal2ProfileVBDPktPeriod": aal2ProfileVBDPktPeriod,
       "aal2ProfileMIBConformance": aal2ProfileMIBConformance,
       "aal2ProfileMIBCompliances": aal2ProfileMIBCompliances,
       "aal2ProfileMIBCompliance": aal2ProfileMIBCompliance,
       "aal2ProfileMIBGroups": aal2ProfileMIBGroups,
       "aal2ProfileGroup": aal2ProfileGroup}
)
