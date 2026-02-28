# SNMP MIB module (CISCO-VISM-CODEC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VISM-CODEC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:12:06 2026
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

(voice,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "voice")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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

ciscoVismCodecMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 97)
)
if mibBuilder.loadTexts:
    ciscoVismCodecMIB.setRevisions(
        ("2005-05-24 00:00",
         "2004-01-07 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVismCodecMIB.setLastUpdated("200505240000Z")
if mibBuilder.loadTexts:
    ciscoVismCodecMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVismCodecMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVismCodecMIB.setDescription("The MIB module contains tables for configurating and maintaining Codec on VISM service module.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_VismCodecTemplateCnfGrp_ObjectIdentity = ObjectIdentity
vismCodecTemplateCnfGrp = _VismCodecTemplateCnfGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 7)
)
_VismCodecTemplateCnfGrpTable_Object = MibTable
vismCodecTemplateCnfGrpTable = _VismCodecTemplateCnfGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 7, 1)
)
if mibBuilder.loadTexts:
    vismCodecTemplateCnfGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    vismCodecTemplateCnfGrpTable.setDescription("This table defines the DSP templates that are applicable on a card basis. It defines the set of codecs supported in each template and the maximum number of DS0s supported on the VISM card for a given template. ")
_VismCodecTemplateCnfGrpEntry_Object = MibTableRow
vismCodecTemplateCnfGrpEntry = _VismCodecTemplateCnfGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 7, 1, 1)
)
vismCodecTemplateCnfGrpEntry.setIndexNames(
    (0, "CISCO-VISM-CODEC-MIB", "vismCodecTemplateNum"),
)
if mibBuilder.loadTexts:
    vismCodecTemplateCnfGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismCodecTemplateCnfGrpEntry.setDescription("An entry is defined for each set of codecs supported. The codecs supported are a combination of : G.711Mu (PCM - Mu-law) G.711A (PCM - A-law) G.726/32 (ADPCM) G.729a (CS-ACELP - Annex A) G.729ab (CS-ACELP - Annex B) clearChannel (clear channel voice) G.723.1-H G.723.1a-H G.723.1-L G.723.1a-L Lossless ")


class _VismCodecTemplateNum_Type(Integer32):
    """Custom type vismCodecTemplateNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_VismCodecTemplateNum_Type.__name__ = "Integer32"
_VismCodecTemplateNum_Object = MibTableColumn
vismCodecTemplateNum = _VismCodecTemplateNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 7, 1, 1, 1),
    _VismCodecTemplateNum_Type()
)
vismCodecTemplateNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismCodecTemplateNum.setStatus("current")
if mibBuilder.loadTexts:
    vismCodecTemplateNum.setDescription("This attribute defines the index for the CodecTemplate table. Template number is input at the time of configuring a template using 'cncodectmpl' CLI command.")


class _VismCodecSupported_Type(Integer32):
    """Custom type vismCodecSupported based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismCodecSupported_Type.__name__ = "Integer32"
_VismCodecSupported_Object = MibTableColumn
vismCodecSupported = _VismCodecSupported_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 7, 1, 1, 2),
    _VismCodecSupported_Type()
)
vismCodecSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismCodecSupported.setStatus("current")
if mibBuilder.loadTexts:
    vismCodecSupported.setDescription("This attribute represents a bit map of Codecs supported in this template. Bit 0 - represents the G.711 Mu-law codec. Bit 1 - represents the G.711 A-law codec. Bit 2 - represents the G.726 at rate 32 kbps. Bit 3 - represents the G.729a codec. Bit 4 - represents the G.729ab codec. Bit 5 - represents clear channel. Bit 6 - represents the G.726 at rate 16 kbps Bit 7 - represents the G.726 at rate 24 kbps Bit 8 - represents the G.726 at rate 40 kbps Bit 9 - Internal use (T.38) Bit 10 - represents the G.723.1-H codec. Bit 11 - represents the G.723.1a-H codec. Bit 12 - represents the G.723.1-L codec. Bit 13 - represents the G.723.1a-L codec. Bit 14 - represents the Lossless codec. ")


class _VismCodecTemplateMaxChanCount_Type(Integer32):
    """Custom type vismCodecTemplateMaxChanCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismCodecTemplateMaxChanCount_Type.__name__ = "Integer32"
_VismCodecTemplateMaxChanCount_Object = MibTableColumn
vismCodecTemplateMaxChanCount = _VismCodecTemplateMaxChanCount_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 7, 1, 1, 3),
    _VismCodecTemplateMaxChanCount_Type()
)
vismCodecTemplateMaxChanCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismCodecTemplateMaxChanCount.setStatus("current")
if mibBuilder.loadTexts:
    vismCodecTemplateMaxChanCount.setDescription("The maximum number of channels supported for this template. ")
_VismCodecCnfGrp_ObjectIdentity = ObjectIdentity
vismCodecCnfGrp = _VismCodecCnfGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 18)
)
_VismCodecCnfTable_Object = MibTable
vismCodecCnfTable = _VismCodecCnfTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 18, 1)
)
if mibBuilder.loadTexts:
    vismCodecCnfTable.setStatus("current")
if mibBuilder.loadTexts:
    vismCodecCnfTable.setDescription("This table contains configuration information about different codecs and their packetization periods. ")
_VismCodecCnfEntry_Object = MibTableRow
vismCodecCnfEntry = _VismCodecCnfEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 18, 1, 1)
)
vismCodecCnfEntry.setIndexNames(
    (0, "CISCO-VISM-CODEC-MIB", "vismCodecCnfIndex"),
)
if mibBuilder.loadTexts:
    vismCodecCnfEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismCodecCnfEntry.setDescription("An entry in the vismCodecCnfTable contains packetization period information for a specific codec. These entries are created by the agent when the card comes up with appropriate default values and the user can modify the packetization period for a particular codec any point in time. ")


class _VismCodecCnfIndex_Type(Integer32):
    """Custom type vismCodecCnfIndex based on Integer32"""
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


_VismCodecCnfIndex_Type.__name__ = "Integer32"
_VismCodecCnfIndex_Object = MibTableColumn
vismCodecCnfIndex = _VismCodecCnfIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 18, 1, 1, 1),
    _VismCodecCnfIndex_Type()
)
vismCodecCnfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismCodecCnfIndex.setStatus("current")
if mibBuilder.loadTexts:
    vismCodecCnfIndex.setDescription("This object is an index to this table. 1 represents G.711u 2 represents G.711a 3 represents G.726 at rate 32 kbps 4 represents G.729a 5 represents G.729ab 6 represents clear channel 7 represents G.726 at rate 16 kbps 8 represents G.726 at rate 24 kbps 9 represents G.726 at rate 40 kbps 10 RESERVED 11 represents G.723.1-H at rate 6.4kbps 12 represents G.723.1a-H at rate 6.4kbps with SID 13 represents G.723.1-L at rate 5.3kbps 14 represents G.723.1a-L at rate 5.3kbps with SID 15 represents Lossless ")


class _VismCodecName_Type(SnmpAdminString):
    """Custom type vismCodecName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_VismCodecName_Type.__name__ = "SnmpAdminString"
_VismCodecName_Object = MibTableColumn
vismCodecName = _VismCodecName_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 18, 1, 1, 2),
    _VismCodecName_Type()
)
vismCodecName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismCodecName.setStatus("current")
if mibBuilder.loadTexts:
    vismCodecName.setDescription("This object holds the name of a codec. For example, index 1 will have G.711u as the codec name index 2 will have G.711a as the codec name and so on. ")


class _VismCodecPktPeriod_Type(Integer32):
    """Custom type vismCodecPktPeriod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(10,
              20,
              30,
              40,
              60)
        )
    )
    namedValues = NamedValues(
        *(("ten", 10),
          ("twenty", 20),
          ("thirty", 30),
          ("fourty", 40),
          ("sixty", 60))
    )


_VismCodecPktPeriod_Type.__name__ = "Integer32"
_VismCodecPktPeriod_Object = MibTableColumn
vismCodecPktPeriod = _VismCodecPktPeriod_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 18, 1, 1, 3),
    _VismCodecPktPeriod_Type()
)
vismCodecPktPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCodecPktPeriod.setStatus("current")
if mibBuilder.loadTexts:
    vismCodecPktPeriod.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vismCodecPktPeriod.setDescription(" This object gives the packetization period for a particular codec. for G.711u allowed values are 10 & 20 for G.711a allowed values are 10 & 20 for G.726 at 32 kbps allowed values are 10, 20, 30 & 40 for G.729a allowed values are 10, 20, 30 & 40 for G.729ab allowed values are 10, 20, 30 & 40 for clear channel allowed values are 10 and 20 for G.726 at 16 kbps allowed values are 10, 20, 30 & 40 for G.726 at 14 kbps allowed values are 10, 20, 30 & 40 for G.726 at 40 kbps allowed values are 10, 20, 30 & 40 for G.723 allowed values are 30 & 60 for Lossless allowed values are 10 and 20 Default value for G.723 is 30, for other codecs it is 10. ")


class _VismCodecPreference_Type(Integer32):
    """Custom type vismCodecPreference based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VismCodecPreference_Type.__name__ = "Integer32"
_VismCodecPreference_Object = MibTableColumn
vismCodecPreference = _VismCodecPreference_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 18, 1, 1, 4),
    _VismCodecPreference_Type()
)
vismCodecPreference.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCodecPreference.setStatus("current")
if mibBuilder.loadTexts:
    vismCodecPreference.setDescription("This object contains the user configured preference for each codec. Lower the number, higher the preference of the codec. If the call agent does not specify the preferred codec list in CRCX(CreateConnection) request then the codec used will be the one of highest preference, as configured in this object. The default preference based on the codec type is G729ab will have preference 1 G729a will have preference 2 G726 at rate 16 kbps will have preference 3 G726 at rate 24 kbps will have preference 4 G726 at rate 32 kbps will have preference 5 G726 at rate 40 kbps will have preference 6 G.711u will have preference 7 for T1 and will have preference 8 for E1 G.711a will have preference 7 for E1 card and will have preference 8 for T1 clearChannel will have preference 9 G723H will have preference 10 G723AH will have preference 11 G723L will have preference 12 G723AL will have preference 13 Lossless will have preference 14 If the preference of a codec is zero then that codec will not be used. ")


class _VismCodecString_Type(SnmpAdminString):
    """Custom type vismCodecString based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_VismCodecString_Type.__name__ = "SnmpAdminString"
_VismCodecString_Object = MibTableColumn
vismCodecString = _VismCodecString_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 18, 1, 1, 5),
    _VismCodecString_Type()
)
vismCodecString.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCodecString.setStatus("current")
if mibBuilder.loadTexts:
    vismCodecString.setDescription("The local connection option or SDP(Session Description Protocol) descriptor string that VISM would get from the call agent for the codec to be used will be in the form of PCMU, PCMA, G726 at rate 32 kbps, G729a, CCD ..... where in PCMU stands for G711u PCMA stands for G711a and CCD stands for clear channel This object serves as a mapping string, and VISM will use the value configured in this object to match the SDP descriptor string obtained for a codec in a CRCX or MDCX(ModifyConnection) message. Since the entries in this table are implicitly created by default the entry with codec = G.711u will have a value of PCMU G.711a will have a value of PCMA clear channel will have a value of CCD G.726 at rate 32 kbps will have G726 at rate 32 kbps G.726 at rate 16 kbps will have G726 at rate 16 kbps G.726 at rate 24 kbps will have G726 at rate 24 kbps G.726 at rate 40 kbps will have G726 at rate 40 kbps G.729a will have G729a G.729ab will have G729ab G.723.1-H will have G723H G.723.1a-H will have G723AH G.723.1-L will have G723L G.723.1a-L will have G723AL Lossless will have Lossless ")


class _VismCodecIanaType_Type(Integer32):
    """Custom type vismCodecIanaType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 127),
    )


_VismCodecIanaType_Type.__name__ = "Integer32"
_VismCodecIanaType_Object = MibTableColumn
vismCodecIanaType = _VismCodecIanaType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 18, 1, 1, 6),
    _VismCodecIanaType_Type()
)
vismCodecIanaType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismCodecIanaType.setStatus("current")
if mibBuilder.loadTexts:
    vismCodecIanaType.setReference("RFC 1890, Table 2 - RTP Profile for Audio and Video Conferences with Minimal Control.")
if mibBuilder.loadTexts:
    vismCodecIanaType.setDescription("This object specifies the payload types (PT) of a codec. PT numbers for CODECS are assigned by IANA(Internet assigned number Authority). If in a SDP string we would just receive an IANA type number and not the codec string, then VISM would use the value in this object to derive the actual codec to be used in the bearer path. ")


class _VismAltCodecString1_Type(SnmpAdminString):
    """Custom type vismAltCodecString1 based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_VismAltCodecString1_Type.__name__ = "SnmpAdminString"
_VismAltCodecString1_Object = MibTableColumn
vismAltCodecString1 = _VismAltCodecString1_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 18, 1, 1, 7),
    _VismAltCodecString1_Type()
)
vismAltCodecString1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAltCodecString1.setStatus("current")
if mibBuilder.loadTexts:
    vismAltCodecString1.setDescription("This is an alternate codec string to that specified in vismCodecString. This object will also serve as a mapping string along with the vismCodecString object and the VISM will use the value in these objects to match the SDP descriptor string obtained for a codec in a CRCX or MDCX(ModifyConnection) message. If alternate codec strings need to be configured, this object will need to be configured first. The local connection option or SDP(Session Description Protocol) descriptor string that VISM would get from the call agent for the codec to be used will be in the form of PCMU, PCMA, G726 at rate 32 kbps, G729a, CCD ..... where in PCMU stands for G711u PCMA stands for G711a and CCD stands for clear channel This is an optional parameter which, if not configured, has a default value as specified. ")


class _VismAltCodecString2_Type(SnmpAdminString):
    """Custom type vismAltCodecString2 based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_VismAltCodecString2_Type.__name__ = "SnmpAdminString"
_VismAltCodecString2_Object = MibTableColumn
vismAltCodecString2 = _VismAltCodecString2_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 18, 1, 1, 8),
    _VismAltCodecString2_Type()
)
vismAltCodecString2.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAltCodecString2.setStatus("current")
if mibBuilder.loadTexts:
    vismAltCodecString2.setDescription("This is an alternate codec string to that specified in vismCodecString and vismAltCodecString1. This object will also serve as a mapping string along with the vismCodecString and vismAltCodecString1 objects and the VISM will use the value in these objects to match the SDP descriptor string obtained for a codec in a CRCX or MDCX(ModifyConnection) message. If alternate codec strings needs to be configured, this object will need to be configured second after vismAltCodecString1. The local connection option or SDP(Session Description Protocol) descriptor string that VISM would get from the call agent for the codec to be used will be in the form of PCMU, PCMA, G726 at rate 32 kbps, G729a, CCD ..... where in PCMU stands for G711u PCMA stands for G711a and CCD stands for clear channel This is an optional parameter which, if not configured, has a default value as specified. ")


class _VismAltCodecString3_Type(SnmpAdminString):
    """Custom type vismAltCodecString3 based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_VismAltCodecString3_Type.__name__ = "SnmpAdminString"
_VismAltCodecString3_Object = MibTableColumn
vismAltCodecString3 = _VismAltCodecString3_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 18, 1, 1, 9),
    _VismAltCodecString3_Type()
)
vismAltCodecString3.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismAltCodecString3.setStatus("current")
if mibBuilder.loadTexts:
    vismAltCodecString3.setDescription("This is an alternate codec string to that specified in vismCodecString vismAltCodecString1 and vismAltCodecString2. This object will also serve as a mapping string along with the vismCodecString, vismAltCodecString1 and vismAltCodecString2 objects and the VISM will use the value in these objects to match the SDP descriptor string obtained for a codec in a CRCX or MDCX(ModifyConnection) message. If alternate codec strings need to be configured, this object will need to be configured third after vismAltCodecString1 and vismAltCodecString2. The local connection option or SDP(Session Description Protocol) descriptor string that VISM would get from the call agent for the codec to be used will be in the form of PCMU, PCMA, G726 at rate 32 kbps, G729a, CCD ..... where in PCMU stands for G711u PCMA stands for G711a and CCD stands for clear channel This is an optional parameter which, if not configured, has a default value as specified. ")
_CiscoVismCodecMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVismCodecMIBConformance = _CiscoVismCodecMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 97, 2)
)
_CiscoVismCodecMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVismCodecMIBCompliances = _CiscoVismCodecMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 97, 2, 1)
)
_CiscoVismCodecMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVismCodecMIBGroups = _CiscoVismCodecMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 97, 2, 2)
)

# Managed Objects groups

ciscoVismCodecCnfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 97, 2, 2, 1)
)
ciscoVismCodecCnfGroup.setObjects(
      *(("CISCO-VISM-CODEC-MIB", "vismCodecCnfIndex"),
        ("CISCO-VISM-CODEC-MIB", "vismCodecName"),
        ("CISCO-VISM-CODEC-MIB", "vismCodecPktPeriod"),
        ("CISCO-VISM-CODEC-MIB", "vismCodecPreference"),
        ("CISCO-VISM-CODEC-MIB", "vismCodecString"),
        ("CISCO-VISM-CODEC-MIB", "vismCodecIanaType"))
)
if mibBuilder.loadTexts:
    ciscoVismCodecCnfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismCodecCnfGroup.setDescription("The collection of objects which are used to represent VISM Codec configuration.")

ciscoVismCodecTemplateGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 97, 2, 2, 2)
)
ciscoVismCodecTemplateGrp.setObjects(
      *(("CISCO-VISM-CODEC-MIB", "vismCodecTemplateNum"),
        ("CISCO-VISM-CODEC-MIB", "vismCodecSupported"),
        ("CISCO-VISM-CODEC-MIB", "vismCodecTemplateMaxChanCount"))
)
if mibBuilder.loadTexts:
    ciscoVismCodecTemplateGrp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismCodecTemplateGrp.setDescription("The collection of objects which are used to represent VISM Codec Template configuration.")

ciscoAltVismCodecCnfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 97, 2, 2, 3)
)
ciscoAltVismCodecCnfGroup.setObjects(
      *(("CISCO-VISM-CODEC-MIB", "vismAltCodecString1"),
        ("CISCO-VISM-CODEC-MIB", "vismAltCodecString2"),
        ("CISCO-VISM-CODEC-MIB", "vismAltCodecString3"))
)
if mibBuilder.loadTexts:
    ciscoAltVismCodecCnfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAltVismCodecCnfGroup.setDescription("The collection of objects which are used to represent non-mandatory objects of the VISM Codec configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVismCodecCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 97, 2, 1, 1)
)
ciscoVismCodecCompliance.setObjects(
      *(("CISCO-VISM-CODEC-MIB", "ciscoVismCodecCnfGroup"),
        ("CISCO-VISM-CODEC-MIB", "ciscoVismCodecTemplateGrp"))
)
if mibBuilder.loadTexts:
    ciscoVismCodecCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoVismCodecCompliance.setDescription("The compliance statement for objects related to VISM Codec module.")

ciscoVismCodecComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 97, 2, 1, 2)
)
ciscoVismCodecComplianceRev1.setObjects(
      *(("CISCO-VISM-CODEC-MIB", "ciscoVismCodecCnfGroup"),
        ("CISCO-VISM-CODEC-MIB", "ciscoVismCodecTemplateGrp"),
        ("CISCO-VISM-CODEC-MIB", "ciscoAltVismCodecCnfGroup"))
)
if mibBuilder.loadTexts:
    ciscoVismCodecComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVismCodecComplianceRev1.setDescription("The compliance statement for objects related to VISM Codec module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VISM-CODEC-MIB",
    **{"vismCodecTemplateCnfGrp": vismCodecTemplateCnfGrp,
       "vismCodecTemplateCnfGrpTable": vismCodecTemplateCnfGrpTable,
       "vismCodecTemplateCnfGrpEntry": vismCodecTemplateCnfGrpEntry,
       "vismCodecTemplateNum": vismCodecTemplateNum,
       "vismCodecSupported": vismCodecSupported,
       "vismCodecTemplateMaxChanCount": vismCodecTemplateMaxChanCount,
       "vismCodecCnfGrp": vismCodecCnfGrp,
       "vismCodecCnfTable": vismCodecCnfTable,
       "vismCodecCnfEntry": vismCodecCnfEntry,
       "vismCodecCnfIndex": vismCodecCnfIndex,
       "vismCodecName": vismCodecName,
       "vismCodecPktPeriod": vismCodecPktPeriod,
       "vismCodecPreference": vismCodecPreference,
       "vismCodecString": vismCodecString,
       "vismCodecIanaType": vismCodecIanaType,
       "vismAltCodecString1": vismAltCodecString1,
       "vismAltCodecString2": vismAltCodecString2,
       "vismAltCodecString3": vismAltCodecString3,
       "ciscoVismCodecMIB": ciscoVismCodecMIB,
       "ciscoVismCodecMIBConformance": ciscoVismCodecMIBConformance,
       "ciscoVismCodecMIBCompliances": ciscoVismCodecMIBCompliances,
       "ciscoVismCodecCompliance": ciscoVismCodecCompliance,
       "ciscoVismCodecComplianceRev1": ciscoVismCodecComplianceRev1,
       "ciscoVismCodecMIBGroups": ciscoVismCodecMIBGroups,
       "ciscoVismCodecCnfGroup": ciscoVismCodecCnfGroup,
       "ciscoVismCodecTemplateGrp": ciscoVismCodecTemplateGrp,
       "ciscoAltVismCodecCnfGroup": ciscoAltVismCodecCnfGroup}
)
