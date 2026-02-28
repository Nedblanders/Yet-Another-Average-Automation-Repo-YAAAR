# SNMP MIB module (CISCO-CAS-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CAS-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:44 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CountryCode,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CountryCode")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex")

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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCasIfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85)
)
if mibBuilder.loadTexts:
    ciscoCasIfMIB.setRevisions(
        ("2004-10-13 00:00",
         "2004-09-30 00:00",
         "2004-01-15 00:00",
         "2003-04-18 00:00",
         "2002-10-02 00:00",
         "1999-01-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCasIfMIB.setLastUpdated("200410130000Z")
if mibBuilder.loadTexts:
    ciscoCasIfMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCasIfMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoCasIfMIB.setDescription("Channel Associated Signal Interface MIB module. This MIB manages the generic CAS (Channel Associated Signal)or DS0 clear channel Interfaces in the router. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CcasIfObjects_ObjectIdentity = ObjectIdentity
ccasIfObjects = _CcasIfObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1)
)
_CcasDS1Objects_ObjectIdentity = ObjectIdentity
ccasDS1Objects = _CcasDS1Objects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 1)
)
_CcasDs1IfCfgTable_Object = MibTable
ccasDs1IfCfgTable = _CcasDs1IfCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ccasDs1IfCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    ccasDs1IfCfgTable.setDescription("The CAS/DS0 General Configuration Table for T1/E1. It contains the CAS/DS0 related standard configuration information for T1/E1. ")
_CcasDs1IfCfgEntry_Object = MibTableRow
ccasDs1IfCfgEntry = _CcasDs1IfCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 1, 1, 1)
)
ccasDs1IfCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ccasDs1IfCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccasDs1IfCfgEntry.setDescription("An entry in the configuration table for each T1/E1. The entry is created when a T1/E1 hardware is detected. ")


class _CcasDs1IfCfgDs0ChannelsConfigurable_Type(OctetString):
    """Custom type ccasDs1IfCfgDs0ChannelsConfigurable based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 4),
    )


_CcasDs1IfCfgDs0ChannelsConfigurable_Type.__name__ = "OctetString"
_CcasDs1IfCfgDs0ChannelsConfigurable_Object = MibTableColumn
ccasDs1IfCfgDs0ChannelsConfigurable = _CcasDs1IfCfgDs0ChannelsConfigurable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 1, 1, 1, 1),
    _CcasDs1IfCfgDs0ChannelsConfigurable_Type()
)
ccasDs1IfCfgDs0ChannelsConfigurable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccasDs1IfCfgDs0ChannelsConfigurable.setStatus("current")
if mibBuilder.loadTexts:
    ccasDs1IfCfgDs0ChannelsConfigurable.setDescription("This object contains the bit map of the available DS0 channel in the DS1. The MSB (most significant bit) is DS0 channel number 1. The missing bytes is default to a value of 0. A 1-bit indicates the channel is available for configuration and a 0-bit indicates it isn't. The length of this object is either 3 octets (for T1) or 4 octets (for E1). The most significant bit is transmitted first. ")
_CcasGrpObjects_ObjectIdentity = ObjectIdentity
ccasGrpObjects = _CcasGrpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2)
)
_CcasGrpGeneralObjects_ObjectIdentity = ObjectIdentity
ccasGrpGeneralObjects = _CcasGrpGeneralObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 1)
)
_CcasGrpCfgTable_Object = MibTable
ccasGrpCfgTable = _CcasGrpCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    ccasGrpCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpCfgTable.setDescription("The CAS/DS0 Group Standard Configuration Table. It contains the general configuration information for the CAS/DS0 group of T1/E1 interfaces. ")
_CcasGrpCfgEntry_Object = MibTableRow
ccasGrpCfgEntry = _CcasGrpCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 1, 1, 1)
)
ccasGrpCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CAS-IF-MIB", "ccasGrpCfgIndex"),
)
if mibBuilder.loadTexts:
    ccasGrpCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpCfgEntry.setDescription("A CAS/DS0 group entry. Each entry consists of the CAS group type and the CAS/DS0 group associated DS0 channels in a T1/E1. The value of ccasGrpCfgDs0Channels must be specified with at least one available DS0 channel in the CAS group associated T1/E1 before a new row in this table can become active(1). The entry of this table can only be created if the CAS/DS0 group associated DS1 ifEntry already exists. ")


class _CcasGrpCfgIndex_Type(Integer32):
    """Custom type ccasGrpCfgIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 30),
    )


_CcasGrpCfgIndex_Type.__name__ = "Integer32"
_CcasGrpCfgIndex_Object = MibTableColumn
ccasGrpCfgIndex = _CcasGrpCfgIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 1, 1, 1, 1),
    _CcasGrpCfgIndex_Type()
)
ccasGrpCfgIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccasGrpCfgIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpCfgIndex.setDescription("An arbitrary index that uniquely identifies a DS0 group in a T1/E1. ")


class _CcasGrpCfgType_Type(Integer32):
    """Custom type ccasGrpCfgType based on Integer32"""
    defaultValue = 1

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
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27)
        )
    )
    namedValues = NamedValues(
        *(("emWinkStart", 1),
          ("emWinkStartFgd", 2),
          ("emImmedStart", 3),
          ("emDelayDial", 4),
          ("fxsLoopStart", 5),
          ("fxsGroundStart", 6),
          ("sasLoopStart", 7),
          ("sasGroundStart", 8),
          ("r2Analog", 9),
          ("r2Digital", 10),
          ("r2Pulse", 11),
          ("p7", 12),
          ("fxoLoopStart", 13),
          ("fxoGroundStart", 14),
          ("fgdOS", 15),
          ("nullSignaling", 16),
          ("r1Itu", 17),
          ("r1Modified", 18),
          ("r1Turkey", 19),
          ("fgdEANA", 20),
          ("emMelImmedStart", 21),
          ("emMelWink", 22),
          ("emMelDelayDial", 23),
          ("fxsMelcas", 24),
          ("fxoMelcas", 25),
          ("extsig", 26),
          ("emLmr", 27))
    )


_CcasGrpCfgType_Type.__name__ = "Integer32"
_CcasGrpCfgType_Object = MibTableColumn
ccasGrpCfgType = _CcasGrpCfgType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 1, 1, 1, 2),
    _CcasGrpCfgType_Type()
)
ccasGrpCfgType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccasGrpCfgType.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpCfgType.setReference("EIA/TIA-464B, chapter 6.2.1.1 Signaling Interface Types. ITU-T Q411 - Specifications of signalling system R2 line signalling, analogue version. ITU-T Q421 - Specifications of signalling system R2 line signalling, digital version. ITU-T R2 Supplement 7 - Specifications of signalling system R2 line signalling, pulsed version. Bellcore, TR-NPL-000258 - Feature Group D section 3.4 for Exchange Access North American section 3.6 for Operator Services Signaling ")
if mibBuilder.loadTexts:
    ccasGrpCfgType.setDescription("The Signaling type of the DS0 group. emWinkStart - CAS E&M Wink Start. emWinkStartFgd - CAS E&M Wink Start with Feature group D. emImmedStart - CAS E&M Immediate Start. emDelayDial - CAS E&M Delay Dial. fxsLoopStart - CAS FXS Loop Start. fxsGroundStart - CAS FXS Ground Start. sasLoopStart - CAS SAS Loop Start. sasGroundStart - CAS SAS Ground Start. r2Analog - R2 ITU Q411. r2Digital - R2 ITU Q421. r2Pulse - R2 ITU Supplement 7. p7 - P7 switch. fgdOS - Bellcore Feature Group D : Operator Services Signaling nullSignaling - 64k clear channel r1Itu - R1 ITU. r1Modified - R1 Modified. r1Turkey - R1 Turkey. fgdEANA - FGD Exchange Access North American. emMelImmedStart - CAS E&M Melcas Immediate Start emMelWink - CAS E&M Melcas Wink Start emMelDelayDial - CAS E&M Melcas Delay Dial fxsMelcas - CAS FXS Melcas fxoMelcas - CAS FXO Melcas extsig - External Signal emLmr - CAS E&M Land Mobil Radio(LMR) interface ")


class _CcasGrpCfgDs0Channels_Type(OctetString):
    """Custom type ccasGrpCfgDs0Channels based on OctetString"""
    defaultHexValue = "00000000"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_CcasGrpCfgDs0Channels_Type.__name__ = "OctetString"
_CcasGrpCfgDs0Channels_Object = MibTableColumn
ccasGrpCfgDs0Channels = _CcasGrpCfgDs0Channels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 1, 1, 1, 3),
    _CcasGrpCfgDs0Channels_Type()
)
ccasGrpCfgDs0Channels.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccasGrpCfgDs0Channels.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpCfgDs0Channels.setDescription("This object contains the bit map of the selected DS0 channels to be added into this group. The MSB (most significant bit) is DS0 channel number 1. For T1, only higher 24 bits are used to specify the the CAS channels for the CAS group. A 1-bit indicates the channel to be added into group and a 0-bit indicates it isn't. ")
_CcasGrpCfgRowStatus_Type = RowStatus
_CcasGrpCfgRowStatus_Object = MibTableColumn
ccasGrpCfgRowStatus = _CcasGrpCfgRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 1, 1, 1, 4),
    _CcasGrpCfgRowStatus_Type()
)
ccasGrpCfgRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccasGrpCfgRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpCfgRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. The corresponding instance of ccasGrpCfgType can not be modified while this object has the value 'active'. ")


class _CcasGrpCfgServiceType_Type(Integer32):
    """Custom type ccasGrpCfgServiceType based on Integer32"""
    defaultValue = 1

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
              10,
              11)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("casServSw56", 2),
          ("casServModem", 3),
          ("casServAuto", 4),
          ("sgcp", 5),
          ("mgcp", 6),
          ("other", 7),
          ("trunkingService", 8),
          ("h248", 9),
          ("ds0xconn", 10),
          ("xgcp", 11))
    )


_CcasGrpCfgServiceType_Type.__name__ = "Integer32"
_CcasGrpCfgServiceType_Object = MibTableColumn
ccasGrpCfgServiceType = _CcasGrpCfgServiceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 1, 1, 1, 5),
    _CcasGrpCfgServiceType_Type()
)
ccasGrpCfgServiceType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccasGrpCfgServiceType.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpCfgServiceType.setDescription("Specify the Service type of the CAS/DS0 group. none - no service type casServSw56 - sw56 service for CAS casServModme - modem service for CAS casServAuto - auto service for CAS sgcp - Simple Gateway Control Protocol (SGCP) service. Used when DS0 is configured for null signaling. mgcp - Media Gateway Control Protocol (MGCP) service. Used when DS0 is configured for null signaling. other - none of the above and the below. trunkingService - This DS0 group is handled by trunking service application. h248 - ITU H.248 Media Gateway Control service. Used when DS0 is configured for null signaling. ds0xconn - Used for DS0 cross connection. xgcp - Media Gateway Control Protocol (MGCP) extension service including TGCP (Trunking Gateway Control Protocol) profiles feature. Used when DS0 is configured for null signaling. ")
_CcasGrpEMObjects_ObjectIdentity = ObjectIdentity
ccasGrpEMObjects = _CcasGrpEMObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2)
)
_CcasGrpEMCfgTable_Object = MibTable
ccasGrpEMCfgTable = _CcasGrpEMCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 1)
)
if mibBuilder.loadTexts:
    ccasGrpEMCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMCfgTable.setDescription("The CAS Group E&M Standard Configuration Table. It contains the CAS E&M group standard configuration information of T1/E1. ")
_CcasGrpEMCfgEntry_Object = MibTableRow
ccasGrpEMCfgEntry = _CcasGrpEMCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 1, 1)
)
ccasGrpEMCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CAS-IF-MIB", "ccasGrpCfgIndex"),
)
if mibBuilder.loadTexts:
    ccasGrpEMCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMCfgEntry.setDescription("An entry in the configuration table for each CAS E&M Group in the T1/E1. The entry is created when the ccasGrpCfgType is configured as 'em' on a T1/E1 via configuration command. The entry is deleted when the CAS Group is de-configured from T1/E1. ")


class _CcasGrpEMCfgDialType_Type(Integer32):
    """Custom type ccasGrpEMCfgDialType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("dtmf", 1),
          ("pulse", 2),
          ("mf", 3))
    )


_CcasGrpEMCfgDialType_Type.__name__ = "Integer32"
_CcasGrpEMCfgDialType_Object = MibTableColumn
ccasGrpEMCfgDialType = _CcasGrpEMCfgDialType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 1, 1, 1),
    _CcasGrpEMCfgDialType_Type()
)
ccasGrpEMCfgDialType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMCfgDialType.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMCfgDialType.setDescription("Specify the addressing type of the CAS group. dtmf - Dual Tone Multi-Frequency (DTMF) digit. pulse - dial pulse. mf - Multi-Frequency (MF) digit. The default value of this object is dtmf(1). ")


class _CcasGrpEMCfgDnisAni_Type(Bits):
    """Custom type ccasGrpEMCfgDnisAni based on Bits"""
    namedValues = NamedValues(
        *(("incomingDnis", 0),
          ("incomingAni", 1),
          ("outgoingDnis", 2),
          ("outgoingAni", 3))
    )

_CcasGrpEMCfgDnisAni_Type.__name__ = "Bits"
_CcasGrpEMCfgDnisAni_Object = MibTableColumn
ccasGrpEMCfgDnisAni = _CcasGrpEMCfgDnisAni_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 1, 1, 2),
    _CcasGrpEMCfgDnisAni_Type()
)
ccasGrpEMCfgDnisAni.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMCfgDnisAni.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMCfgDnisAni.setDescription("Specify the type of Destination Number Identification Service (DNIS) and Automatic Number Identification (ANI) support. MF tone supports both ANI and DNIS services. The DTMF tone only supports both incoming and outgoing DNIS. incomingDnis - support incoming DNIS feature. incomingAni - support incoming ANI feature. outgoingDnis - support outgoing DNIS feature. outgoingAni - support outgoing ANI feature. The default value of this object is '00'H. ")


class _CcasGrpEMCfgLmrMCap_Type(Integer32):
    """Custom type ccasGrpEMCfgLmrMCap based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("inact", 1),
          ("audio", 2),
          ("dial", 3))
    )


_CcasGrpEMCfgLmrMCap_Type.__name__ = "Integer32"
_CcasGrpEMCfgLmrMCap_Object = MibTableColumn
ccasGrpEMCfgLmrMCap = _CcasGrpEMCfgLmrMCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 1, 1, 3),
    _CcasGrpEMCfgLmrMCap_Type()
)
ccasGrpEMCfgLmrMCap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMCfgLmrMCap.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMCfgLmrMCap.setDescription("The M lead behavior of E&M LMR interface. inact - The m-lead status should be ignored. audio - The m-lead status is used to control generating voice packet. dial - The first m-lead off to on status indicates call setup request. The following m-lead status change during the call should be ignored. ")


class _CcasGrpEMCfgLmrECap_Type(Integer32):
    """Custom type ccasGrpEMCfgLmrECap based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("seize", 4),
          ("voice", 5),
          ("inactive", 6))
    )


_CcasGrpEMCfgLmrECap_Type.__name__ = "Integer32"
_CcasGrpEMCfgLmrECap_Object = MibTableColumn
ccasGrpEMCfgLmrECap = _CcasGrpEMCfgLmrECap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 1, 1, 4),
    _CcasGrpEMCfgLmrECap_Type()
)
ccasGrpEMCfgLmrECap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMCfgLmrECap.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMCfgLmrECap.setDescription("The E lead behavior of E&M LMR interface. seize - The e-lead used as seize signal. voice - The e-lead status is used to indicate voice packet received or not. inactive -- e-lead is inactive. ")


class _CcasGrpEMCfgAutoGainControl_Type(TruthValue):
    """Custom type ccasGrpEMCfgAutoGainControl based on TruthValue"""
    defaultValue = 2


_CcasGrpEMCfgAutoGainControl_Type.__name__ = "TruthValue"
_CcasGrpEMCfgAutoGainControl_Object = MibTableColumn
ccasGrpEMCfgAutoGainControl = _CcasGrpEMCfgAutoGainControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 1, 1, 5),
    _CcasGrpEMCfgAutoGainControl_Type()
)
ccasGrpEMCfgAutoGainControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMCfgAutoGainControl.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMCfgAutoGainControl.setDescription("This object is used to enabling or disabling automatic gain control on this interface. AGC allows dsp to adjust the input voice volume and avoid rapid voice volume change. ")
_CcasGrpEMTmTable_Object = MibTable
ccasGrpEMTmTable = _CcasGrpEMTmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2)
)
if mibBuilder.loadTexts:
    ccasGrpEMTmTable.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmTable.setDescription("The E&M interface Timing Parameters table. It contains the configuration of the various E&M signaling protocol timing parameters. ")
_CcasGrpEMTmEntry_Object = MibTableRow
ccasGrpEMTmEntry = _CcasGrpEMTmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1)
)
if mibBuilder.loadTexts:
    ccasGrpEMTmEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmEntry.setDescription("An entry in the E&M Timing Parameters Table for each E&M interface.")


class _CcasGrpEMTmClearWaitDuration_Type(Integer32):
    """Custom type ccasGrpEMTmClearWaitDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(200, 2000),
    )


_CcasGrpEMTmClearWaitDuration_Type.__name__ = "Integer32"
_CcasGrpEMTmClearWaitDuration_Object = MibTableColumn
ccasGrpEMTmClearWaitDuration = _CcasGrpEMTmClearWaitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 1),
    _CcasGrpEMTmClearWaitDuration_Type()
)
ccasGrpEMTmClearWaitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMTmClearWaitDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmClearWaitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpEMTmClearWaitDuration.setDescription("Time of Inactive incoming seizure signal to declare call cleared. This object is relevant to the interfaces in the CAS group if the ccasGrpCfgType object is emWinkStart(1) or emWinkStartFgd(2). The default value of this object is 400 milliseconds.")


class _CcasGrpEMTmMaxWinkWaitDuration_Type(Integer32):
    """Custom type ccasGrpEMTmMaxWinkWaitDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 5000),
    )


_CcasGrpEMTmMaxWinkWaitDuration_Type.__name__ = "Integer32"
_CcasGrpEMTmMaxWinkWaitDuration_Object = MibTableColumn
ccasGrpEMTmMaxWinkWaitDuration = _CcasGrpEMTmMaxWinkWaitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 2),
    _CcasGrpEMTmMaxWinkWaitDuration_Type()
)
ccasGrpEMTmMaxWinkWaitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMTmMaxWinkWaitDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmMaxWinkWaitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpEMTmMaxWinkWaitDuration.setDescription("Maximum wink wait duration for sending out wink start signaling. This object is relevant to the interfaces in the CAS group if the ccasGrpCfgType object is emWinkStart(1) or emWinkStartFgd(2). The default value of this object is 200 milliseconds.")


class _CcasGrpEMTmMaxWinkDuration_Type(Integer32):
    """Custom type ccasGrpEMTmMaxWinkDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 3000),
    )


_CcasGrpEMTmMaxWinkDuration_Type.__name__ = "Integer32"
_CcasGrpEMTmMaxWinkDuration_Object = MibTableColumn
ccasGrpEMTmMaxWinkDuration = _CcasGrpEMTmMaxWinkDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 3),
    _CcasGrpEMTmMaxWinkDuration_Type()
)
ccasGrpEMTmMaxWinkDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMTmMaxWinkDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmMaxWinkDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpEMTmMaxWinkDuration.setDescription("Maximum wink duration for sending out wink start signaling. This object is relevant to the interfaces in the CAS group if the ccasGrpCfgType object is emWinkStart(1) or emWinkStartFgd(2). The default value of this object is 200 milliseconds.")


class _CcasGrpEMTmDelayStart_Type(Integer32):
    """Custom type ccasGrpEMTmDelayStart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(20, 2000),
    )


_CcasGrpEMTmDelayStart_Type.__name__ = "Integer32"
_CcasGrpEMTmDelayStart_Object = MibTableColumn
ccasGrpEMTmDelayStart = _CcasGrpEMTmDelayStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 4),
    _CcasGrpEMTmDelayStart_Type()
)
ccasGrpEMTmDelayStart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMTmDelayStart.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmDelayStart.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpEMTmDelayStart.setDescription("Timing of generation of outgoing delayed start signal from detection of incoming seizure. This object is relevant to the interfaces of the CAS group if the ccasGrpCfgType object is emDelayDial(4). The default value of this object is 300 milliseconds.")


class _CcasGrpEMTmMaxDelayDuration_Type(Integer32):
    """Custom type ccasGrpEMTmMaxDelayDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 5000),
    )


_CcasGrpEMTmMaxDelayDuration_Type.__name__ = "Integer32"
_CcasGrpEMTmMaxDelayDuration_Object = MibTableColumn
ccasGrpEMTmMaxDelayDuration = _CcasGrpEMTmMaxDelayDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 5),
    _CcasGrpEMTmMaxDelayDuration_Type()
)
ccasGrpEMTmMaxDelayDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMTmMaxDelayDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmMaxDelayDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpEMTmMaxDelayDuration.setDescription("Maximum delay signal duration for sending out delay dial signaling. This object is relevant to the interfaces in the CAS group if the ccasGrpCfgType object is emDelayDial(4). The default value of this object is 2000 milliseconds.")


class _CcasGrpEMTmMinDelayPulseWidth_Type(Integer32):
    """Custom type ccasGrpEMTmMinDelayPulseWidth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(140, 5000),
    )


_CcasGrpEMTmMinDelayPulseWidth_Type.__name__ = "Integer32"
_CcasGrpEMTmMinDelayPulseWidth_Object = MibTableColumn
ccasGrpEMTmMinDelayPulseWidth = _CcasGrpEMTmMinDelayPulseWidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 6),
    _CcasGrpEMTmMinDelayPulseWidth_Type()
)
ccasGrpEMTmMinDelayPulseWidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMTmMinDelayPulseWidth.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmMinDelayPulseWidth.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpEMTmMinDelayPulseWidth.setDescription("Minimum delay-dial pulse duration for incoming call. If the value of this object is 0, then no delay-dial is sent to the far end for the incoming call. This object is relevant to the interfaces in the CAS group if the ccasGrpCfgType object is emDelayDial(4). The default value of this object is 140 milliseconds.")


class _CcasGrpEMTmDigitDuration_Type(Integer32):
    """Custom type ccasGrpEMTmDigitDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 500),
    )


_CcasGrpEMTmDigitDuration_Type.__name__ = "Integer32"
_CcasGrpEMTmDigitDuration_Object = MibTableColumn
ccasGrpEMTmDigitDuration = _CcasGrpEMTmDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 7),
    _CcasGrpEMTmDigitDuration_Type()
)
ccasGrpEMTmDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMTmDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpEMTmDigitDuration.setDescription("Outgoing DTMF/MF digit duration in milliseconds. This object is not relevant to the addressing timing of the interfaces in the CAS group if ccasGrpCfgDialType is dtmf or R2 tone. The default value of this object is 100 milliseconds. ")


class _CcasGrpEMTmInterDigitDuration_Type(Integer32):
    """Custom type ccasGrpEMTmInterDigitDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 500),
    )


_CcasGrpEMTmInterDigitDuration_Type.__name__ = "Integer32"
_CcasGrpEMTmInterDigitDuration_Object = MibTableColumn
ccasGrpEMTmInterDigitDuration = _CcasGrpEMTmInterDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 8),
    _CcasGrpEMTmInterDigitDuration_Type()
)
ccasGrpEMTmInterDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMTmInterDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmInterDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpEMTmInterDigitDuration.setDescription("Outgoing DTMF/MF inter-digit duration in milliseconds. This object is not relevant to the addressing timing of the interfaces in the CAS group if ccasGrpCfgDialType is dtmf or R2 tone. The default value of this object is 100 milliseconds. ")


class _CcasGrpEMTmPulseRate_Type(Integer32):
    """Custom type ccasGrpEMTmPulseRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 20),
    )


_CcasGrpEMTmPulseRate_Type.__name__ = "Integer32"
_CcasGrpEMTmPulseRate_Object = MibTableColumn
ccasGrpEMTmPulseRate = _CcasGrpEMTmPulseRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 9),
    _CcasGrpEMTmPulseRate_Type()
)
ccasGrpEMTmPulseRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMTmPulseRate.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmPulseRate.setUnits("pulses per second")
if mibBuilder.loadTexts:
    ccasGrpEMTmPulseRate.setDescription("Outgoing Pulse dialing rate in pulses per second (pps). This object is relevant to the addressing timing of the interfaces in the CAS group only if ccasGrpCfgDialType is pulse. The default value of this object is 10 pps. ")


class _CcasGrpEMTmPulseInterDigitDuration_Type(Integer32):
    """Custom type ccasGrpEMTmPulseInterDigitDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CcasGrpEMTmPulseInterDigitDuration_Type.__name__ = "Integer32"
_CcasGrpEMTmPulseInterDigitDuration_Object = MibTableColumn
ccasGrpEMTmPulseInterDigitDuration = _CcasGrpEMTmPulseInterDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 10),
    _CcasGrpEMTmPulseInterDigitDuration_Type()
)
ccasGrpEMTmPulseInterDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMTmPulseInterDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmPulseInterDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpEMTmPulseInterDigitDuration.setDescription("Outgoing Pulse dialing inter-digit timing in milliseconds. This object is relevant to the addressing timing of the interfaces in the CAS group only if ccasGrpCfgDialType is pulse. The default value of this object is 500 milliseconds. ")


class _CcasGrpEMTmVoiceHangover_Type(Integer32):
    """Custom type ccasGrpEMTmVoiceHangover based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )


_CcasGrpEMTmVoiceHangover_Type.__name__ = "Integer32"
_CcasGrpEMTmVoiceHangover_Object = MibTableColumn
ccasGrpEMTmVoiceHangover = _CcasGrpEMTmVoiceHangover_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 11),
    _CcasGrpEMTmVoiceHangover_Type()
)
ccasGrpEMTmVoiceHangover.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMTmVoiceHangover.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmVoiceHangover.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpEMTmVoiceHangover.setDescription("The hangover time used to determine there is no more voice packet arrived. The default value of this object is 250 milliseconds. ")


class _CcasGrpEMTmLmrTeardown_Type(Integer32):
    """Custom type ccasGrpEMTmLmrTeardown based on Integer32"""
    defaultValue = 1800

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(5, 60000),
    )


_CcasGrpEMTmLmrTeardown_Type.__name__ = "Integer32"
_CcasGrpEMTmLmrTeardown_Object = MibTableColumn
ccasGrpEMTmLmrTeardown = _CcasGrpEMTmLmrTeardown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 12),
    _CcasGrpEMTmLmrTeardown_Type()
)
ccasGrpEMTmLmrTeardown.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMTmLmrTeardown.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmLmrTeardown.setUnits("seconds")
if mibBuilder.loadTexts:
    ccasGrpEMTmLmrTeardown.setDescription("LMR port tear down timeout. This object is relevant to the waiting time of teardown call on LMR port. If the value of this object is '-1', then the timeout is disable. ")


class _CcasGrpEMTmPttXmt_Type(Integer32):
    """Custom type ccasGrpEMTmPttXmt based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 30),
    )


_CcasGrpEMTmPttXmt_Type.__name__ = "Integer32"
_CcasGrpEMTmPttXmt_Object = MibTableColumn
ccasGrpEMTmPttXmt = _CcasGrpEMTmPttXmt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 13),
    _CcasGrpEMTmPttXmt_Type()
)
ccasGrpEMTmPttXmt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMTmPttXmt.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmPttXmt.setUnits("minutes")
if mibBuilder.loadTexts:
    ccasGrpEMTmPttXmt.setDescription("This object signifies LMR port maximum transmit time. This object is relevant to how long LMR port can continue transmit voice packet without pause. ")


class _CcasGrpEMTmPttRcv_Type(Integer32):
    """Custom type ccasGrpEMTmPttRcv based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 30),
    )


_CcasGrpEMTmPttRcv_Type.__name__ = "Integer32"
_CcasGrpEMTmPttRcv_Object = MibTableColumn
ccasGrpEMTmPttRcv = _CcasGrpEMTmPttRcv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 14),
    _CcasGrpEMTmPttRcv_Type()
)
ccasGrpEMTmPttRcv.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpEMTmPttRcv.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmPttRcv.setUnits("minutes")
if mibBuilder.loadTexts:
    ccasGrpEMTmPttRcv.setDescription("This object signifies LMR port maximum receive time. This object is relevant to how long LMR port can continue receive voice packet without pause. ")


class _CcasGrpEMTmDelayVoice_Type(Integer32):
    """Custom type ccasGrpEMTmDelayVoice based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1500),
    )


_CcasGrpEMTmDelayVoice_Type.__name__ = "Integer32"
_CcasGrpEMTmDelayVoice_Object = MibTableColumn
ccasGrpEMTmDelayVoice = _CcasGrpEMTmDelayVoice_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 2, 2, 1, 15),
    _CcasGrpEMTmDelayVoice_Type()
)
ccasGrpEMTmDelayVoice.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccasGrpEMTmDelayVoice.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpEMTmDelayVoice.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpEMTmDelayVoice.setDescription("This object is relevant to how long LMR will delay sending the voice packet to the LMR port. ")
_CcasGrpLineObjects_ObjectIdentity = ObjectIdentity
ccasGrpLineObjects = _CcasGrpLineObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 3)
)
_CcasGrpLineCfgTable_Object = MibTable
ccasGrpLineCfgTable = _CcasGrpLineCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 3, 1)
)
if mibBuilder.loadTexts:
    ccasGrpLineCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpLineCfgTable.setDescription("The CAS Group FXS/SAS Standard Configuration Table. It contains the CAS FXS/SAS group standard configuration information of T1/E1. ")
_CcasGrpLineCfgEntry_Object = MibTableRow
ccasGrpLineCfgEntry = _CcasGrpLineCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 3, 1, 1)
)
ccasGrpLineCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CAS-IF-MIB", "ccasGrpCfgIndex"),
)
if mibBuilder.loadTexts:
    ccasGrpLineCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpLineCfgEntry.setDescription("An entry in the configuration table for each CAS FXS/SAS Group in the T1/E1. The entry is created when the ccasGrpCfgType is configured as 'fxs' or 'sas' on a T1/E1 via configuration command. The entry is deleted when the CAS Group is de-configured from T1/E1. ")


class _CcasGrpLineCfgNumberRings_Type(Integer32):
    """Custom type ccasGrpLineCfgNumberRings based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10),
    )


_CcasGrpLineCfgNumberRings_Type.__name__ = "Integer32"
_CcasGrpLineCfgNumberRings_Object = MibTableColumn
ccasGrpLineCfgNumberRings = _CcasGrpLineCfgNumberRings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 3, 1, 1, 1),
    _CcasGrpLineCfgNumberRings_Type()
)
ccasGrpLineCfgNumberRings.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpLineCfgNumberRings.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpLineCfgNumberRings.setUnits("rings")
if mibBuilder.loadTexts:
    ccasGrpLineCfgNumberRings.setDescription("The number of rings detected before closing loop. If the value of this object is 0, then the managed system answers immediately after the interface detects a incoming seizure if the ccasGrpCfgType is 'fxsGroundStart' or 'sasGroundStart'. The default value of this object is 1 ring. ")
_CcasGrpLineCfgSupDisconnect_Type = TruthValue
_CcasGrpLineCfgSupDisconnect_Object = MibTableColumn
ccasGrpLineCfgSupDisconnect = _CcasGrpLineCfgSupDisconnect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 3, 1, 1, 2),
    _CcasGrpLineCfgSupDisconnect_Type()
)
ccasGrpLineCfgSupDisconnect.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpLineCfgSupDisconnect.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpLineCfgSupDisconnect.setDescription(" Specifies whether a supervisory disconnect signal will be presented to the interface when the connected party at the interface hangs up. this object is only relevant to the ccasGrpCfgType is fxsLoopStart or sasLoopStart. The default value of this object is 'true'. ")


class _CcasGrpLineCfgDialType_Type(Integer32):
    """Custom type ccasGrpLineCfgDialType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dtmf", 1),
          ("pulse", 2))
    )


_CcasGrpLineCfgDialType_Type.__name__ = "Integer32"
_CcasGrpLineCfgDialType_Object = MibTableColumn
ccasGrpLineCfgDialType = _CcasGrpLineCfgDialType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 3, 1, 1, 3),
    _CcasGrpLineCfgDialType_Type()
)
ccasGrpLineCfgDialType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpLineCfgDialType.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpLineCfgDialType.setDescription("Specify the addressing type of the CAS group. dtmf - Dual Tone Multi-Frequency (DTMF) digit. pulse - dial pulse. The default value of this object is dtmf(1). ")
_CcasGrpLineTmTable_Object = MibTable
ccasGrpLineTmTable = _CcasGrpLineTmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 3, 2)
)
if mibBuilder.loadTexts:
    ccasGrpLineTmTable.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpLineTmTable.setDescription("The FXS/SAS interface Timing Parameters table. It contains the configuration of the various FXS/SAS signaling protocol timing parameters. ")
_CcasGrpLineTmEntry_Object = MibTableRow
ccasGrpLineTmEntry = _CcasGrpLineTmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 3, 2, 1)
)
if mibBuilder.loadTexts:
    ccasGrpLineTmEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpLineTmEntry.setDescription("An entry in the FXS/SAS Timing Parameters Table for each FXS/SAS interface.")


class _CcasGrpLineTmDigitDuration_Type(Integer32):
    """Custom type ccasGrpLineTmDigitDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 500),
    )


_CcasGrpLineTmDigitDuration_Type.__name__ = "Integer32"
_CcasGrpLineTmDigitDuration_Object = MibTableColumn
ccasGrpLineTmDigitDuration = _CcasGrpLineTmDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 3, 2, 1, 1),
    _CcasGrpLineTmDigitDuration_Type()
)
ccasGrpLineTmDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpLineTmDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpLineTmDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpLineTmDigitDuration.setDescription("Outgoing DTMF digit duration in milliseconds. This object is not relevant to the addressing timing of the interfaces in the CAS group if ccasGrpLineCfgDialType is dtmf. The default value of this object is 100 milliseconds. ")


class _CcasGrpLineTmInterDigitDuration_Type(Integer32):
    """Custom type ccasGrpLineTmInterDigitDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 500),
    )


_CcasGrpLineTmInterDigitDuration_Type.__name__ = "Integer32"
_CcasGrpLineTmInterDigitDuration_Object = MibTableColumn
ccasGrpLineTmInterDigitDuration = _CcasGrpLineTmInterDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 3, 2, 1, 2),
    _CcasGrpLineTmInterDigitDuration_Type()
)
ccasGrpLineTmInterDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpLineTmInterDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpLineTmInterDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpLineTmInterDigitDuration.setDescription("Outgoing DTMF inter-digit duration in milliseconds. This object is not relevant to the addressing timing of the interfaces in the CAS group if ccasGrpLineCfgDialType is dtmf. The default value of this object is 100 milliseconds. ")


class _CcasGrpLineTmPulseRate_Type(Integer32):
    """Custom type ccasGrpLineTmPulseRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 20),
    )


_CcasGrpLineTmPulseRate_Type.__name__ = "Integer32"
_CcasGrpLineTmPulseRate_Object = MibTableColumn
ccasGrpLineTmPulseRate = _CcasGrpLineTmPulseRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 3, 2, 1, 3),
    _CcasGrpLineTmPulseRate_Type()
)
ccasGrpLineTmPulseRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpLineTmPulseRate.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpLineTmPulseRate.setUnits("pulses per second")
if mibBuilder.loadTexts:
    ccasGrpLineTmPulseRate.setDescription("Outgoing Pulse dialing rate in pulses per second (pps). This object is relevant to the addressing timing of the interfaces in the CAS group only if ccasGrpStaCfgDialType is pulse. The default value of this object is 10 pps. ")


class _CcasGrpLineTmPulseInterDigitDuration_Type(Integer32):
    """Custom type ccasGrpLineTmPulseInterDigitDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CcasGrpLineTmPulseInterDigitDuration_Type.__name__ = "Integer32"
_CcasGrpLineTmPulseInterDigitDuration_Object = MibTableColumn
ccasGrpLineTmPulseInterDigitDuration = _CcasGrpLineTmPulseInterDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 3, 2, 1, 4),
    _CcasGrpLineTmPulseInterDigitDuration_Type()
)
ccasGrpLineTmPulseInterDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpLineTmPulseInterDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpLineTmPulseInterDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpLineTmPulseInterDigitDuration.setDescription("Outgoing Pulse dialing inter-digit timing in milliseconds. This object is relevant to the addressing timing of the interfaces in the CAS group only if ccasGrpStaCfgDialType is pulse. The default value of this object is 500 milliseconds. ")
_CcasGrpStaObjects_ObjectIdentity = ObjectIdentity
ccasGrpStaObjects = _CcasGrpStaObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 4)
)
_CcasGrpStaCfgTable_Object = MibTable
ccasGrpStaCfgTable = _CcasGrpStaCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 4, 1)
)
if mibBuilder.loadTexts:
    ccasGrpStaCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpStaCfgTable.setDescription("The FXO/SAO standard configuration table. It contains FXO/SAO configuration parameters, one entry per FXO/SAO interface. The configuration information of this table is set by its default setting when the CAS group is created by the configuration commands. ")
_CcasGrpStaCfgEntry_Object = MibTableRow
ccasGrpStaCfgEntry = _CcasGrpStaCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 4, 1, 1)
)
ccasGrpStaCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CAS-IF-MIB", "ccasGrpCfgIndex"),
)
if mibBuilder.loadTexts:
    ccasGrpStaCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpStaCfgEntry.setDescription("An entry in the standard configuration table for each FXO/SAO Group. The entry is created when the ccasGrpCfgType is configured as 'fxo' or 'sao' on a T1/E1 via configuration command. The entry is deleted when the CAS Group is de-configured from T1/E1. ")


class _CcasGrpStaCfgNumberRings_Type(Integer32):
    """Custom type ccasGrpStaCfgNumberRings based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_CcasGrpStaCfgNumberRings_Type.__name__ = "Integer32"
_CcasGrpStaCfgNumberRings_Object = MibTableColumn
ccasGrpStaCfgNumberRings = _CcasGrpStaCfgNumberRings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 4, 1, 1, 1),
    _CcasGrpStaCfgNumberRings_Type()
)
ccasGrpStaCfgNumberRings.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpStaCfgNumberRings.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpStaCfgNumberRings.setUnits("rings")
if mibBuilder.loadTexts:
    ccasGrpStaCfgNumberRings.setDescription("The number of rings sent before sending reorder to the originator and releasing resources. If the value of this object is 0, then sending reorder to the originator is disabled. The default value of this object is 20 rings. ")


class _CcasGrpStaCfgDialType_Type(Integer32):
    """Custom type ccasGrpStaCfgDialType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dtmf", 1),
          ("pulse", 2))
    )


_CcasGrpStaCfgDialType_Type.__name__ = "Integer32"
_CcasGrpStaCfgDialType_Object = MibTableColumn
ccasGrpStaCfgDialType = _CcasGrpStaCfgDialType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 4, 1, 1, 2),
    _CcasGrpStaCfgDialType_Type()
)
ccasGrpStaCfgDialType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpStaCfgDialType.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpStaCfgDialType.setDescription("Specify the addressing type of the CAS group. dtmf - Dual Tone Multi-Frequency (DTMF) digit. pulse - dial pulse. The default value of this object is dtmf(1). ")
_CcasGrpStaTmTable_Object = MibTable
ccasGrpStaTmTable = _CcasGrpStaTmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 4, 2)
)
if mibBuilder.loadTexts:
    ccasGrpStaTmTable.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpStaTmTable.setDescription("The FXO/SAO interface Timing Parameters table. It contains the configuration of the various FXO/SAO signaling protocol timing parameters. ")
_CcasGrpStaTmEntry_Object = MibTableRow
ccasGrpStaTmEntry = _CcasGrpStaTmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 4, 2, 1)
)
if mibBuilder.loadTexts:
    ccasGrpStaTmEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpStaTmEntry.setDescription("An entry in the FXO/SAO Timing Parameters Table for each FXO/SAO interface.")


class _CcasGrpStaTmDigitDuration_Type(Integer32):
    """Custom type ccasGrpStaTmDigitDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 500),
    )


_CcasGrpStaTmDigitDuration_Type.__name__ = "Integer32"
_CcasGrpStaTmDigitDuration_Object = MibTableColumn
ccasGrpStaTmDigitDuration = _CcasGrpStaTmDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 4, 2, 1, 1),
    _CcasGrpStaTmDigitDuration_Type()
)
ccasGrpStaTmDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpStaTmDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpStaTmDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpStaTmDigitDuration.setDescription("Outgoing DTMF digit duration in milliseconds. This object is not relevant to the addressing timing of the interfaces in the CAS group if ccasGrpStaCfgDialType is dtmf. The default value of this object is 100 milliseconds. ")


class _CcasGrpStaTmInterDigitDuration_Type(Integer32):
    """Custom type ccasGrpStaTmInterDigitDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 500),
    )


_CcasGrpStaTmInterDigitDuration_Type.__name__ = "Integer32"
_CcasGrpStaTmInterDigitDuration_Object = MibTableColumn
ccasGrpStaTmInterDigitDuration = _CcasGrpStaTmInterDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 4, 2, 1, 2),
    _CcasGrpStaTmInterDigitDuration_Type()
)
ccasGrpStaTmInterDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpStaTmInterDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpStaTmInterDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpStaTmInterDigitDuration.setDescription("Outgoing DTMF inter-digit duration in milliseconds. This object is not relevant to the addressing timing of the interfaces in the CAS group if ccasGrpStaCfgDialType is dtmf. The default value of this object is 100 milliseconds. ")


class _CcasGrpStaTmPulseRate_Type(Integer32):
    """Custom type ccasGrpStaTmPulseRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 20),
    )


_CcasGrpStaTmPulseRate_Type.__name__ = "Integer32"
_CcasGrpStaTmPulseRate_Object = MibTableColumn
ccasGrpStaTmPulseRate = _CcasGrpStaTmPulseRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 4, 2, 1, 3),
    _CcasGrpStaTmPulseRate_Type()
)
ccasGrpStaTmPulseRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpStaTmPulseRate.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpStaTmPulseRate.setUnits("pulses per second")
if mibBuilder.loadTexts:
    ccasGrpStaTmPulseRate.setDescription("Outgoing Pulse dialing rate in pulses per second (pps). This object is relevant to the addressing timing of the interfaces in the CAS group only if ccasGrpStaCfgDialType is pulse. The default value of this object is 10 pps. ")


class _CcasGrpStaTmPulseInterDigitDuration_Type(Integer32):
    """Custom type ccasGrpStaTmPulseInterDigitDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CcasGrpStaTmPulseInterDigitDuration_Type.__name__ = "Integer32"
_CcasGrpStaTmPulseInterDigitDuration_Object = MibTableColumn
ccasGrpStaTmPulseInterDigitDuration = _CcasGrpStaTmPulseInterDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 4, 2, 1, 4),
    _CcasGrpStaTmPulseInterDigitDuration_Type()
)
ccasGrpStaTmPulseInterDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpStaTmPulseInterDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpStaTmPulseInterDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccasGrpStaTmPulseInterDigitDuration.setDescription("Outgoing Pulse dialing inter-digit timing in milliseconds. This object is relevant to the addressing timing of the interfaces in the CAS group only if ccasGrpStaCfgDialType is pulse. The default value of this object is 500 milliseconds. ")
_CcasGrpABCDObjects_ObjectIdentity = ObjectIdentity
ccasGrpABCDObjects = _CcasGrpABCDObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 5)
)
_CcasGrpABCDCfgTable_Object = MibTable
ccasGrpABCDCfgTable = _CcasGrpABCDCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 5, 1)
)
if mibBuilder.loadTexts:
    ccasGrpABCDCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpABCDCfgTable.setDescription("The CAS group custom ABCD bits configuration table for E1. It contains A/B/C/D bits handling objects, one entry per CAS group on an E1 interface. ")
_CcasGrpABCDCfgEntry_Object = MibTableRow
ccasGrpABCDCfgEntry = _CcasGrpABCDCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 5, 1, 1)
)
ccasGrpABCDCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CAS-IF-MIB", "ccasGrpCfgIndex"),
)
if mibBuilder.loadTexts:
    ccasGrpABCDCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpABCDCfgEntry.setDescription("An entry in the custom ABCD configuration table for each CAS Group on an E1 interface. The entry is created when a CAS group is configured on a E1. The entry is deleted when the CAS Group is de-configured from E1. ")


class _CcasGrpABCDCfgInvertBits_Type(Bits):
    """Custom type ccasGrpABCDCfgInvertBits based on Bits"""
    namedValues = NamedValues(
        *(("dBit", 0),
          ("cBit", 1),
          ("bBit", 2),
          ("aBit", 3))
    )

_CcasGrpABCDCfgInvertBits_Type.__name__ = "Bits"
_CcasGrpABCDCfgInvertBits_Object = MibTableColumn
ccasGrpABCDCfgInvertBits = _CcasGrpABCDCfgInvertBits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 5, 1, 1, 1),
    _CcasGrpABCDCfgInvertBits_Type()
)
ccasGrpABCDCfgInvertBits.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpABCDCfgInvertBits.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpABCDCfgInvertBits.setDescription("Specify the A/B/C/D bit mask to invert the A/B/C/D bits value before the A/B/C/D bits are sent or after the A/B/C/D bits are received. 1-bit - enable bit inversion. 0-bit - disable bit inversion. The default value of this object is '00'H. ")


class _CcasGrpABCDCfgUnusedBits_Type(Bits):
    """Custom type ccasGrpABCDCfgUnusedBits based on Bits"""
    namedValues = NamedValues(
        *(("dBit", 0),
          ("cBit", 1),
          ("bBit", 2),
          ("aBit", 3))
    )

_CcasGrpABCDCfgUnusedBits_Type.__name__ = "Bits"
_CcasGrpABCDCfgUnusedBits_Object = MibTableColumn
ccasGrpABCDCfgUnusedBits = _CcasGrpABCDCfgUnusedBits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 2, 5, 1, 1, 2),
    _CcasGrpABCDCfgUnusedBits_Type()
)
ccasGrpABCDCfgUnusedBits.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasGrpABCDCfgUnusedBits.setStatus("current")
if mibBuilder.loadTexts:
    ccasGrpABCDCfgUnusedBits.setDescription("Specify the Unused A/B/C/D bit values to transmit. If any A/B/C/D bit is unused, the bit values in this object will be used to transmit for the unused A/B/C/D bits. The default value of this object is '00'H ")
_CcasChannelObjects_ObjectIdentity = ObjectIdentity
ccasChannelObjects = _CcasChannelObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 3)
)
_CcasChannelCfgTable_Object = MibTable
ccasChannelCfgTable = _CcasChannelCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ccasChannelCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    ccasChannelCfgTable.setDescription("The CAS channel Standard Configuration Table. It contains the standard configuration information of CAS channel of T1/E1. ")
_CcasChannelCfgEntry_Object = MibTableRow
ccasChannelCfgEntry = _CcasChannelCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 3, 1, 1)
)
ccasChannelCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ccasChannelCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccasChannelCfgEntry.setDescription("An entry in the configuration table for each CAS channel. The entry is created when a CAS channel is configured on a T1/E1 via configuration command. The entry is deleted when the CAS channel is de-configured from T1/E1. ")
_CcasChannelCfgDS1IfIndex_Type = InterfaceIndex
_CcasChannelCfgDS1IfIndex_Object = MibTableColumn
ccasChannelCfgDS1IfIndex = _CcasChannelCfgDS1IfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 3, 1, 1, 1),
    _CcasChannelCfgDS1IfIndex_Type()
)
ccasChannelCfgDS1IfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccasChannelCfgDS1IfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccasChannelCfgDS1IfIndex.setDescription("the ifIndex of this CAS channel associated T1/E1. ")


class _CcasChannelCfgGroup_Type(Integer32):
    """Custom type ccasChannelCfgGroup based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 30),
    )


_CcasChannelCfgGroup_Type.__name__ = "Integer32"
_CcasChannelCfgGroup_Object = MibTableColumn
ccasChannelCfgGroup = _CcasChannelCfgGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 3, 1, 1, 2),
    _CcasChannelCfgGroup_Type()
)
ccasChannelCfgGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccasChannelCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccasChannelCfgGroup.setDescription("The CAS channel associated CAS group number. ")


class _CcasChannelCfgTimeSlot_Type(Integer32):
    """Custom type ccasChannelCfgTimeSlot based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 31),
    )


_CcasChannelCfgTimeSlot_Type.__name__ = "Integer32"
_CcasChannelCfgTimeSlot_Object = MibTableColumn
ccasChannelCfgTimeSlot = _CcasChannelCfgTimeSlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 3, 1, 1, 3),
    _CcasChannelCfgTimeSlot_Type()
)
ccasChannelCfgTimeSlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccasChannelCfgTimeSlot.setStatus("current")
if mibBuilder.loadTexts:
    ccasChannelCfgTimeSlot.setDescription("The CAS channel associated T1/E1 timeslot.")
_CcasChannelCfgBusyOut_Type = TruthValue
_CcasChannelCfgBusyOut_Object = MibTableColumn
ccasChannelCfgBusyOut = _CcasChannelCfgBusyOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 3, 1, 1, 4),
    _CcasChannelCfgBusyOut_Type()
)
ccasChannelCfgBusyOut.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasChannelCfgBusyOut.setStatus("current")
if mibBuilder.loadTexts:
    ccasChannelCfgBusyOut.setDescription("The CAS channel busyout configuration. true - the CAS channel is busied out. false - the CAS is normal. The default value for this object is 'false'. ")
_CcasChannelStatusTable_Object = MibTable
ccasChannelStatusTable = _CcasChannelStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 3, 2)
)
if mibBuilder.loadTexts:
    ccasChannelStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ccasChannelStatusTable.setDescription("The CAS channel Status Table. It contains general information about the status of CAS channel. ")
_CcasChannelStatusEntry_Object = MibTableRow
ccasChannelStatusEntry = _CcasChannelStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 3, 2, 1)
)
if mibBuilder.loadTexts:
    ccasChannelStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccasChannelStatusEntry.setDescription("An entry in the status table for each CAS channel. ")


class _CcasChannelStatusRecvSignalBits_Type(Bits):
    """Custom type ccasChannelStatusRecvSignalBits based on Bits"""
    namedValues = NamedValues(
        *(("dBit", 0),
          ("cBit", 1),
          ("bBit", 2),
          ("aBit", 3))
    )

_CcasChannelStatusRecvSignalBits_Type.__name__ = "Bits"
_CcasChannelStatusRecvSignalBits_Object = MibTableColumn
ccasChannelStatusRecvSignalBits = _CcasChannelStatusRecvSignalBits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 3, 2, 1, 1),
    _CcasChannelStatusRecvSignalBits_Type()
)
ccasChannelStatusRecvSignalBits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccasChannelStatusRecvSignalBits.setStatus("current")
if mibBuilder.loadTexts:
    ccasChannelStatusRecvSignalBits.setReference("EIA/TIA-464B, chapter 6.2 Digital Signaling and Supervision ")
if mibBuilder.loadTexts:
    ccasChannelStatusRecvSignalBits.setDescription("The receive ABCD signaling bits for the CAS channel. aBit - the signaling bit in the 6th frame bBit - the signaling bit in the 12th frame cBit - the signaling bit in the 18th frame dBit - the signaling bit in the 24th frame the cBit and dBit are only valid for E1 or T1 interface is operating in extended superframe (ESF) mode. ")
_CcasChannelStatusBusyOut_Type = TruthValue
_CcasChannelStatusBusyOut_Object = MibTableColumn
ccasChannelStatusBusyOut = _CcasChannelStatusBusyOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 3, 2, 1, 2),
    _CcasChannelStatusBusyOut_Type()
)
ccasChannelStatusBusyOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccasChannelStatusBusyOut.setStatus("current")
if mibBuilder.loadTexts:
    ccasChannelStatusBusyOut.setDescription("The CAS channel busyout state. true - the CAS channel is busied out. false - the CAS is normal. ")


class _CcasChannelStatusInfoType_Type(Integer32):
    """Custom type ccasChannelStatusInfoType based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("speech", 2),
          ("data56", 3),
          ("audio31", 4),
          ("audio7", 5),
          ("video", 6),
          ("fax", 7),
          ("modem", 8))
    )


_CcasChannelStatusInfoType_Type.__name__ = "Integer32"
_CcasChannelStatusInfoType_Object = MibTableColumn
ccasChannelStatusInfoType = _CcasChannelStatusInfoType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 3, 2, 1, 3),
    _CcasChannelStatusInfoType_Type()
)
ccasChannelStatusInfoType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccasChannelStatusInfoType.setStatus("current")
if mibBuilder.loadTexts:
    ccasChannelStatusInfoType.setReference("Q.931 [8], chapter 4.5.5, octet 3 of bearer capability information element, combined with the User Rate (as defined in octets 5 and 5a to 5d), if rate adoption is being used.")
if mibBuilder.loadTexts:
    ccasChannelStatusInfoType.setDescription("The Information Transfer Capability for the current or last call. unknown - If since system startup there has been no call on this interface, this object has a value of unknown(1). speech - refers to a non-data connection data56 - 56k data. audio31 - audio 3.1 kHz; refers to data mode connections audio7 - audio 7 kHz; refer to data mode connections; 'Unrestricted digital information with tones/ announcements'. video - as defined in Q.931 fax - Facsimile modem - V.3x modem ")


class _CcasChannelStatusXmitSignalBits_Type(Bits):
    """Custom type ccasChannelStatusXmitSignalBits based on Bits"""
    namedValues = NamedValues(
        *(("dBit", 0),
          ("cBit", 1),
          ("bBit", 2),
          ("aBit", 3))
    )

_CcasChannelStatusXmitSignalBits_Type.__name__ = "Bits"
_CcasChannelStatusXmitSignalBits_Object = MibTableColumn
ccasChannelStatusXmitSignalBits = _CcasChannelStatusXmitSignalBits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 3, 2, 1, 4),
    _CcasChannelStatusXmitSignalBits_Type()
)
ccasChannelStatusXmitSignalBits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccasChannelStatusXmitSignalBits.setStatus("current")
if mibBuilder.loadTexts:
    ccasChannelStatusXmitSignalBits.setReference("EIA/TIA-464B, chapter 6.2 Digital Signaling and Supervision ")
if mibBuilder.loadTexts:
    ccasChannelStatusXmitSignalBits.setDescription("The transmit ABCD signaling bits for the CAS channel. aBit - the signaling bit in the 6th frame bBit - the signaling bit in the 12th frame cBit - the signaling bit in the 18th frame dBit - the signaling bit in the 24th frame the cBit and dBit are only valid for E1 or T1 interface is operating in extended superframe (ESF) mode. ")
_CcasVoiceCfgObjects_ObjectIdentity = ObjectIdentity
ccasVoiceCfgObjects = _CcasVoiceCfgObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4)
)
_CcasVoiceCfgTable_Object = MibTable
ccasVoiceCfgTable = _CcasVoiceCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ccasVoiceCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceCfgTable.setDescription("The voice specific configuration Table. It contains information about the voice related configuration parameters for a CAS group. ")
_CcasVoiceCfgEntry_Object = MibTableRow
ccasVoiceCfgEntry = _CcasVoiceCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4, 1, 1)
)
ccasVoiceCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CAS-IF-MIB", "ccasGrpCfgIndex"),
)
if mibBuilder.loadTexts:
    ccasVoiceCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceCfgEntry.setDescription("An entry in the voice specific configuration table for each CAS/DS0 group of a DS1. The entry is created if the associated CAS/DS0 group is created and the voice hardware is detected to support the voice capability for the CAS/DS0 group in the managed system. The entry is deleted when its associated CAS/DS0 group is deleted. ")
_CcasVoiceCfgNoiseRegEnable_Type = TruthValue
_CcasVoiceCfgNoiseRegEnable_Object = MibTableColumn
ccasVoiceCfgNoiseRegEnable = _CcasVoiceCfgNoiseRegEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4, 1, 1, 1),
    _CcasVoiceCfgNoiseRegEnable_Type()
)
ccasVoiceCfgNoiseRegEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasVoiceCfgNoiseRegEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceCfgNoiseRegEnable.setDescription("The object indicates whether or not the background noise should be played to fill silence gaps if VAD is activated. The default value of this object is 'true'. ")
_CcasVoiceCfgNonLinearProcEnable_Type = TruthValue
_CcasVoiceCfgNonLinearProcEnable_Object = MibTableColumn
ccasVoiceCfgNonLinearProcEnable = _CcasVoiceCfgNonLinearProcEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4, 1, 1, 2),
    _CcasVoiceCfgNonLinearProcEnable_Type()
)
ccasVoiceCfgNonLinearProcEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasVoiceCfgNonLinearProcEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceCfgNonLinearProcEnable.setDescription("The object indicates whether or not the Nonlinear Processing is enabled for the interface. The default value of this object is 'true'. ")


class _CcasVoiceCfgMusicOnHoldThreshold_Type(Integer32):
    """Custom type ccasVoiceCfgMusicOnHoldThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-70, -30),
    )


_CcasVoiceCfgMusicOnHoldThreshold_Type.__name__ = "Integer32"
_CcasVoiceCfgMusicOnHoldThreshold_Object = MibTableColumn
ccasVoiceCfgMusicOnHoldThreshold = _CcasVoiceCfgMusicOnHoldThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4, 1, 1, 3),
    _CcasVoiceCfgMusicOnHoldThreshold_Type()
)
ccasVoiceCfgMusicOnHoldThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasVoiceCfgMusicOnHoldThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceCfgMusicOnHoldThreshold.setUnits("dBm")
if mibBuilder.loadTexts:
    ccasVoiceCfgMusicOnHoldThreshold.setDescription("The object specifies the Music On Hold Threshold for the interface. The default value of this object is -38 dBm. ")


class _CcasVoiceCfgInGain_Type(Integer32):
    """Custom type ccasVoiceCfgInGain based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-6, 14),
    )


_CcasVoiceCfgInGain_Type.__name__ = "Integer32"
_CcasVoiceCfgInGain_Object = MibTableColumn
ccasVoiceCfgInGain = _CcasVoiceCfgInGain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4, 1, 1, 4),
    _CcasVoiceCfgInGain_Type()
)
ccasVoiceCfgInGain.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasVoiceCfgInGain.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceCfgInGain.setUnits("dB")
if mibBuilder.loadTexts:
    ccasVoiceCfgInGain.setDescription("This object contains the amount of gain inserted at the receiver side of the interface. The input gain settings only define a gain/loss relative to the 0 dB setting. The absolute loss at the 0 dB setting could be implementation dependent based on the desired network loss plan. The default value of this object is 0 dB (decibel). ")


class _CcasVoiceCfgOutAttn_Type(Integer32):
    """Custom type ccasVoiceCfgOutAttn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 14),
    )


_CcasVoiceCfgOutAttn_Type.__name__ = "Integer32"
_CcasVoiceCfgOutAttn_Object = MibTableColumn
ccasVoiceCfgOutAttn = _CcasVoiceCfgOutAttn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4, 1, 1, 5),
    _CcasVoiceCfgOutAttn_Type()
)
ccasVoiceCfgOutAttn.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasVoiceCfgOutAttn.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceCfgOutAttn.setUnits("dB")
if mibBuilder.loadTexts:
    ccasVoiceCfgOutAttn.setDescription("This object contains the amount of attenuation inserted at the transmit side of the interface. The output attenuation settings only define a loss relative to the 0 dB setting. The absolute loss at the 0 dB setting could be implementation dependent based on the desired network loss plan. The default value of this object is 0 dB (decibel). ")
_CcasVoiceCfgEchoCancelEnable_Type = TruthValue
_CcasVoiceCfgEchoCancelEnable_Object = MibTableColumn
ccasVoiceCfgEchoCancelEnable = _CcasVoiceCfgEchoCancelEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4, 1, 1, 6),
    _CcasVoiceCfgEchoCancelEnable_Type()
)
ccasVoiceCfgEchoCancelEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasVoiceCfgEchoCancelEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceCfgEchoCancelEnable.setDescription("The object specifies whether or not the Echo Cancellation is enabled for the interface. The default value of this object is 'true'. ")


class _CcasVoiceCfgEchoCancelCoverage_Type(Integer32):
    """Custom type ccasVoiceCfgEchoCancelCoverage based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("echoCanceller8ms", 1),
          ("echoCanceller16ms", 2),
          ("echoCanceller24ms", 3),
          ("echoCanceller32ms", 4),
          ("echoCanceller64ms", 5),
          ("echoCanceller128ms", 6))
    )


_CcasVoiceCfgEchoCancelCoverage_Type.__name__ = "Integer32"
_CcasVoiceCfgEchoCancelCoverage_Object = MibTableColumn
ccasVoiceCfgEchoCancelCoverage = _CcasVoiceCfgEchoCancelCoverage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4, 1, 1, 7),
    _CcasVoiceCfgEchoCancelCoverage_Type()
)
ccasVoiceCfgEchoCancelCoverage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasVoiceCfgEchoCancelCoverage.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceCfgEchoCancelCoverage.setDescription("The object specifies the Echo Canceller coverage for the interface. This object is valid if the ccasVoiceCfgEchoCancelEnable object is 'true'. echoCanceller8ms - 8 milliseconds echo canceller coverage. echoCanceller16ms - 16 milliseconds echo canceller coverage. echoCanceller24ms - 24 milliseconds echo canceller coverage. echoCanceller32ms - 32 milliseconds echo canceller coverage. echoCanceller64ms - 64 milliseconds echo canceller coverage. echoCanceller128ms- 128 milliseconds echo canceller coverage. The default value of this object is echoCanceller8ms. ")


class _CcasVoiceCfgConnectionMode_Type(Integer32):
    """Custom type ccasVoiceCfgConnectionMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("normal", 1),
          ("trunk", 2),
          ("plar", 3))
    )


_CcasVoiceCfgConnectionMode_Type.__name__ = "Integer32"
_CcasVoiceCfgConnectionMode_Object = MibTableColumn
ccasVoiceCfgConnectionMode = _CcasVoiceCfgConnectionMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4, 1, 1, 8),
    _CcasVoiceCfgConnectionMode_Type()
)
ccasVoiceCfgConnectionMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasVoiceCfgConnectionMode.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceCfgConnectionMode.setDescription("The object indicates the connection mode of the interface. normal - the interface acts normally to handle incoming and outgoing call. trunk - the interface acts in trunking mode. trunking mode causes two interfaces (on either the same or different routers) to be always conferenced together, and for telephony signaling to be passed transparently through the VoIP system rather than trapped and interpreted by the session application on the router(s). plar - the interface acts in PLAR (private line automatic ringdown) mode. PLAR is handled by associating a peer directly with an interface such that when the interface goes off-hook, that peer is used to setup the second call leg and conference them together without the caller having to dial any digits. ")


class _CcasVoiceCfgConnectionNumber_Type(DisplayString):
    """Custom type ccasVoiceCfgConnectionNumber based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CcasVoiceCfgConnectionNumber_Type.__name__ = "DisplayString"
_CcasVoiceCfgConnectionNumber_Object = MibTableColumn
ccasVoiceCfgConnectionNumber = _CcasVoiceCfgConnectionNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4, 1, 1, 9),
    _CcasVoiceCfgConnectionNumber_Type()
)
ccasVoiceCfgConnectionNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasVoiceCfgConnectionNumber.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceCfgConnectionNumber.setDescription("This is the E.164 phone number that is used to establish connection with trunking mode or PLAR mode. If the ccasVoiceCfgConnectionMode is 'normal', then this object will be a zero length string. ")


class _CcasVoiceCfgInitialDigitTimeOut_Type(Integer32):
    """Custom type ccasVoiceCfgInitialDigitTimeOut based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 120),
    )


_CcasVoiceCfgInitialDigitTimeOut_Type.__name__ = "Integer32"
_CcasVoiceCfgInitialDigitTimeOut_Object = MibTableColumn
ccasVoiceCfgInitialDigitTimeOut = _CcasVoiceCfgInitialDigitTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4, 1, 1, 10),
    _CcasVoiceCfgInitialDigitTimeOut_Type()
)
ccasVoiceCfgInitialDigitTimeOut.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasVoiceCfgInitialDigitTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceCfgInitialDigitTimeOut.setUnits("seconds")
if mibBuilder.loadTexts:
    ccasVoiceCfgInitialDigitTimeOut.setDescription("This is the initial digit timeout that indicates the amount of time the managed system waits for an initial input digit from the caller. The timer is activated when the call is accepted and is deactivated upon digit input. If the timer expires, the caller is signaled through the appropriate tone and the call is abandoned. The value of zero disables the timer. The default value of this object is 10 seconds. ")


class _CcasVoiceCfgInterDigitTimeOut_Type(Integer32):
    """Custom type ccasVoiceCfgInterDigitTimeOut based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 120),
    )


_CcasVoiceCfgInterDigitTimeOut_Type.__name__ = "Integer32"
_CcasVoiceCfgInterDigitTimeOut_Object = MibTableColumn
ccasVoiceCfgInterDigitTimeOut = _CcasVoiceCfgInterDigitTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4, 1, 1, 11),
    _CcasVoiceCfgInterDigitTimeOut_Type()
)
ccasVoiceCfgInterDigitTimeOut.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasVoiceCfgInterDigitTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceCfgInterDigitTimeOut.setUnits("seconds")
if mibBuilder.loadTexts:
    ccasVoiceCfgInterDigitTimeOut.setDescription("This is the inter-digit timeout that indicates the amount of time the managed system waits for a subsequent input digit from the caller. The timer is started upon receipt of an input digit and restarted as each digit is received until the destination address is identified. If the timer expires and no destination address is identified, the caller is signaled through the appropriate tone and the call is abandoned. The value of zero disables the timer. The default value of this object is 10 seconds. ")
_CcasVoiceCfgRegionalTone_Type = CountryCode
_CcasVoiceCfgRegionalTone_Object = MibTableColumn
ccasVoiceCfgRegionalTone = _CcasVoiceCfgRegionalTone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 4, 1, 1, 12),
    _CcasVoiceCfgRegionalTone_Type()
)
ccasVoiceCfgRegionalTone.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasVoiceCfgRegionalTone.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceCfgRegionalTone.setDescription("This object contains the current regional setting for the call progress tone to be used by this CAS group. ")
_CcasXgcpCfgObjects_ObjectIdentity = ObjectIdentity
ccasXgcpCfgObjects = _CcasXgcpCfgObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 5)
)
_CcasXgcpCfgTable_Object = MibTable
ccasXgcpCfgTable = _CcasXgcpCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 5, 1)
)
if mibBuilder.loadTexts:
    ccasXgcpCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    ccasXgcpCfgTable.setDescription("The XGCP configuration Table contains information about DS0 usage by XGCP(SGCP/MGCP). XGCP is meant to represent both Simple Gateway Control Protocol (SGCP) and Media Gateway Control Protocol (MGCP). ")
_CcasXgcpCfgEntry_Object = MibTableRow
ccasXgcpCfgEntry = _CcasXgcpCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 5, 1, 1)
)
ccasXgcpCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CAS-IF-MIB", "ccasGrpCfgIndex"),
)
if mibBuilder.loadTexts:
    ccasXgcpCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccasXgcpCfgEntry.setDescription("An entry in the configuration table for each DS0 group of a DS1. The entry is created if the DS0 group is configured as null-signaling and ccasGrpCfgServiceType is configured as either sgcp or mgcp. The entry is deleted when the signaling type is configured as non null-signaling. ")


class _CcasXgcpCfgCotToneCo1_Type(Integer32):
    """Custom type ccasXgcpCfgCotToneCo1 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(280, 3800),
    )


_CcasXgcpCfgCotToneCo1_Type.__name__ = "Integer32"
_CcasXgcpCfgCotToneCo1_Object = MibTableColumn
ccasXgcpCfgCotToneCo1 = _CcasXgcpCfgCotToneCo1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 5, 1, 1, 1),
    _CcasXgcpCfgCotToneCo1_Type()
)
ccasXgcpCfgCotToneCo1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasXgcpCfgCotToneCo1.setStatus("current")
if mibBuilder.loadTexts:
    ccasXgcpCfgCotToneCo1.setUnits("hertz")
if mibBuilder.loadTexts:
    ccasXgcpCfgCotToneCo1.setReference("Bellcore GR-317-CORE spec, Rev 3, Nov. 1996, section 3.1.1.3. ")
if mibBuilder.loadTexts:
    ccasXgcpCfgCotToneCo1.setDescription("This object specifies the continuity test tone frequencies for co1. Co1 is the COT tone frequency from the terminating switch in transponder mode and is from the originating switch in loopback mode. ")


class _CcasXgcpCfgCotToneCo2_Type(Integer32):
    """Custom type ccasXgcpCfgCotToneCo2 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(280, 3800),
    )


_CcasXgcpCfgCotToneCo2_Type.__name__ = "Integer32"
_CcasXgcpCfgCotToneCo2_Object = MibTableColumn
ccasXgcpCfgCotToneCo2 = _CcasXgcpCfgCotToneCo2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 1, 5, 1, 1, 2),
    _CcasXgcpCfgCotToneCo2_Type()
)
ccasXgcpCfgCotToneCo2.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccasXgcpCfgCotToneCo2.setStatus("current")
if mibBuilder.loadTexts:
    ccasXgcpCfgCotToneCo2.setUnits("hertz")
if mibBuilder.loadTexts:
    ccasXgcpCfgCotToneCo2.setReference("Bellcore GR-317-CORE spec, Rev 3, Nov. 1996, section 3.1.1.3. ")
if mibBuilder.loadTexts:
    ccasXgcpCfgCotToneCo2.setDescription("This object specifies the continuity test tone frequencies for co2. Co2 is the COT tone frequency from the originating switch only in transponder mode. ")
_CcasIfMIBConformance_ObjectIdentity = ObjectIdentity
ccasIfMIBConformance = _CcasIfMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3)
)
_CcasIfMIBCompliances_ObjectIdentity = ObjectIdentity
ccasIfMIBCompliances = _CcasIfMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 1)
)
_CcasIfMIBGroups_ObjectIdentity = ObjectIdentity
ccasIfMIBGroups = _CcasIfMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 2)
)
ccasGrpEMCfgEntry.registerAugmentions(
    ("CISCO-CAS-IF-MIB",
     "ccasGrpEMTmEntry")
)
ccasGrpEMTmEntry.setIndexNames(*ccasGrpEMCfgEntry.getIndexNames())
ccasGrpLineCfgEntry.registerAugmentions(
    ("CISCO-CAS-IF-MIB",
     "ccasGrpLineTmEntry")
)
ccasGrpLineTmEntry.setIndexNames(*ccasGrpLineCfgEntry.getIndexNames())
ccasGrpStaCfgEntry.registerAugmentions(
    ("CISCO-CAS-IF-MIB",
     "ccasGrpStaTmEntry")
)
ccasGrpStaTmEntry.setIndexNames(*ccasGrpStaCfgEntry.getIndexNames())
ccasChannelCfgEntry.registerAugmentions(
    ("CISCO-CAS-IF-MIB",
     "ccasChannelStatusEntry")
)
ccasChannelStatusEntry.setIndexNames(*ccasChannelCfgEntry.getIndexNames())

# Managed Objects groups

ccasIfDS1Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 2, 1)
)
ccasIfDS1Group.setObjects(
    ("CISCO-CAS-IF-MIB", "ccasDs1IfCfgDs0ChannelsConfigurable")
)
if mibBuilder.loadTexts:
    ccasIfDS1Group.setStatus("current")
if mibBuilder.loadTexts:
    ccasIfDS1Group.setDescription("The collection of objects providing CAS/DS0 related T1/E1 information. ")

ccasGeneralInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 2, 2)
)
ccasGeneralInfoGroup.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasGrpCfgType"),
        ("CISCO-CAS-IF-MIB", "ccasGrpCfgDs0Channels"),
        ("CISCO-CAS-IF-MIB", "ccasGrpCfgRowStatus"),
        ("CISCO-CAS-IF-MIB", "ccasChannelCfgDS1IfIndex"),
        ("CISCO-CAS-IF-MIB", "ccasChannelCfgGroup"),
        ("CISCO-CAS-IF-MIB", "ccasChannelCfgTimeSlot"),
        ("CISCO-CAS-IF-MIB", "ccasChannelCfgBusyOut"),
        ("CISCO-CAS-IF-MIB", "ccasChannelStatusRecvSignalBits"),
        ("CISCO-CAS-IF-MIB", "ccasChannelStatusBusyOut"),
        ("CISCO-CAS-IF-MIB", "ccasChannelStatusInfoType"),
        ("CISCO-CAS-IF-MIB", "ccasChannelStatusXmitSignalBits"))
)
if mibBuilder.loadTexts:
    ccasGeneralInfoGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ccasGeneralInfoGroup.setDescription("A collection of objects providing general information applicable to Channel Associated Signaling interfaces. ")

ccasEMGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 2, 3)
)
ccasEMGroup.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasGrpEMCfgDialType"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMCfgDnisAni"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmClearWaitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmMaxWinkWaitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmMaxWinkDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmDelayStart"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmMaxDelayDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmMinDelayPulseWidth"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmDigitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmInterDigitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmPulseRate"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmPulseInterDigitDuration"))
)
if mibBuilder.loadTexts:
    ccasEMGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccasEMGroup.setDescription("A collection of objects providing information applicable to the CAS E&M signal interfaces. ")

ccasLineGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 2, 4)
)
ccasLineGroup.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasGrpLineCfgNumberRings"),
        ("CISCO-CAS-IF-MIB", "ccasGrpLineCfgSupDisconnect"),
        ("CISCO-CAS-IF-MIB", "ccasGrpLineCfgDialType"),
        ("CISCO-CAS-IF-MIB", "ccasGrpLineTmDigitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpLineTmInterDigitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpLineTmPulseRate"),
        ("CISCO-CAS-IF-MIB", "ccasGrpLineTmPulseInterDigitDuration"))
)
if mibBuilder.loadTexts:
    ccasLineGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccasLineGroup.setDescription("A collection of objects providing information applicable to the CAS FXS/SAS signal interfaces. ")

ccasStaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 2, 5)
)
ccasStaGroup.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasGrpStaCfgNumberRings"),
        ("CISCO-CAS-IF-MIB", "ccasGrpStaCfgDialType"),
        ("CISCO-CAS-IF-MIB", "ccasGrpStaTmDigitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpStaTmInterDigitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpStaTmPulseRate"),
        ("CISCO-CAS-IF-MIB", "ccasGrpStaTmPulseInterDigitDuration"))
)
if mibBuilder.loadTexts:
    ccasStaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccasStaGroup.setDescription("A collection of objects providing information applicable to the CAS FXO/SAO signal interfaces. ")

ccasCustomABCDGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 2, 6)
)
ccasCustomABCDGroup.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasGrpABCDCfgInvertBits"),
        ("CISCO-CAS-IF-MIB", "ccasGrpABCDCfgUnusedBits"))
)
if mibBuilder.loadTexts:
    ccasCustomABCDGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccasCustomABCDGroup.setDescription("A collection of objects providing ABCD bits configuration information applicable to the CAS group on E1 interface. ")

ccasVoiceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 2, 7)
)
ccasVoiceGroup.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasVoiceCfgNoiseRegEnable"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceCfgNonLinearProcEnable"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceCfgMusicOnHoldThreshold"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceCfgInGain"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceCfgOutAttn"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceCfgEchoCancelEnable"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceCfgEchoCancelCoverage"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceCfgConnectionMode"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceCfgConnectionNumber"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceCfgInitialDigitTimeOut"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceCfgInterDigitTimeOut"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceCfgRegionalTone"))
)
if mibBuilder.loadTexts:
    ccasVoiceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccasVoiceGroup.setDescription("A collection of objects providing information applicable to the CAS/DS0 group that supports voice capability. ")

ccasGeneralInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 2, 8)
)
ccasGeneralInfoGroupRev1.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasGrpCfgType"),
        ("CISCO-CAS-IF-MIB", "ccasGrpCfgDs0Channels"),
        ("CISCO-CAS-IF-MIB", "ccasGrpCfgServiceType"),
        ("CISCO-CAS-IF-MIB", "ccasGrpCfgRowStatus"))
)
if mibBuilder.loadTexts:
    ccasGeneralInfoGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ccasGeneralInfoGroupRev1.setDescription("A collection of objects providing general information applicable to CAS/DS0 interfaces. ")

ccasChannelInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 2, 9)
)
ccasChannelInfoGroup.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasChannelCfgDS1IfIndex"),
        ("CISCO-CAS-IF-MIB", "ccasChannelCfgGroup"),
        ("CISCO-CAS-IF-MIB", "ccasChannelCfgTimeSlot"),
        ("CISCO-CAS-IF-MIB", "ccasChannelCfgBusyOut"),
        ("CISCO-CAS-IF-MIB", "ccasChannelStatusRecvSignalBits"),
        ("CISCO-CAS-IF-MIB", "ccasChannelStatusBusyOut"),
        ("CISCO-CAS-IF-MIB", "ccasChannelStatusInfoType"),
        ("CISCO-CAS-IF-MIB", "ccasChannelStatusXmitSignalBits"))
)
if mibBuilder.loadTexts:
    ccasChannelInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccasChannelInfoGroup.setDescription("A collection of objects providing channel signaling information applicable to Channel Associated Signaling interfaces. ")

ccasXgcpCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 2, 10)
)
ccasXgcpCfgGroup.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasXgcpCfgCotToneCo1"),
        ("CISCO-CAS-IF-MIB", "ccasXgcpCfgCotToneCo2"))
)
if mibBuilder.loadTexts:
    ccasXgcpCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccasXgcpCfgGroup.setDescription("A collection of objects providing XGCP specific information applicable to DS0. ")

ccasEMGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 2, 11)
)
ccasEMGroupRev1.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasGrpEMCfgDialType"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMCfgDnisAni"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmClearWaitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmMaxWinkWaitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmMaxWinkDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmDelayStart"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmMaxDelayDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmMinDelayPulseWidth"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmDigitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmInterDigitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmPulseRate"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmPulseInterDigitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMCfgLmrMCap"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMCfgLmrECap"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmVoiceHangover"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmLmrTeardown"))
)
if mibBuilder.loadTexts:
    ccasEMGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccasEMGroupRev1.setDescription("A collection of objects providing information applicable to the CAS E&M signal interfaces. ")

ccasEMGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 2, 12)
)
ccasEMGroupRev2.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasGrpEMCfgDialType"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMCfgDnisAni"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmClearWaitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmMaxWinkWaitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmMaxWinkDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmDelayStart"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmMaxDelayDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmMinDelayPulseWidth"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmDigitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmInterDigitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmPulseRate"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmPulseInterDigitDuration"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMCfgLmrMCap"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMCfgLmrECap"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmVoiceHangover"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmLmrTeardown"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMCfgAutoGainControl"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmPttXmt"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmPttRcv"),
        ("CISCO-CAS-IF-MIB", "ccasGrpEMTmDelayVoice"))
)
if mibBuilder.loadTexts:
    ccasEMGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ccasEMGroupRev2.setDescription("A collection of objects providing information applicable to the CAS E&M signal interfaces. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ccasIfMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 1, 1)
)
ccasIfMIBCompliance.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasIfDS1Group"),
        ("CISCO-CAS-IF-MIB", "ccasGeneralInfoGroup"),
        ("CISCO-CAS-IF-MIB", "ccasEMGroup"),
        ("CISCO-CAS-IF-MIB", "ccasLineGroup"),
        ("CISCO-CAS-IF-MIB", "ccasStaGroup"),
        ("CISCO-CAS-IF-MIB", "ccasCustomABCDGroup"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceGroup"))
)
if mibBuilder.loadTexts:
    ccasIfMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ccasIfMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Voice Digital interface MIB")

ccasIfMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 1, 2)
)
ccasIfMIBComplianceRev1.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasIfDS1Group"),
        ("CISCO-CAS-IF-MIB", "ccasGeneralInfoGroupRev1"),
        ("CISCO-CAS-IF-MIB", "ccasEMGroupRev1"),
        ("CISCO-CAS-IF-MIB", "ccasLineGroup"),
        ("CISCO-CAS-IF-MIB", "ccasStaGroup"),
        ("CISCO-CAS-IF-MIB", "ccasCustomABCDGroup"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceGroup"),
        ("CISCO-CAS-IF-MIB", "ccasChannelInfoGroup"),
        ("CISCO-CAS-IF-MIB", "ccasXgcpCfgGroup"))
)
if mibBuilder.loadTexts:
    ccasIfMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ccasIfMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco Voice Digital interface MIB")

ccasIfMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 1, 3)
)
ccasIfMIBComplianceRev2.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasIfDS1Group"),
        ("CISCO-CAS-IF-MIB", "ccasGeneralInfoGroupRev1"),
        ("CISCO-CAS-IF-MIB", "ccasEMGroupRev1"),
        ("CISCO-CAS-IF-MIB", "ccasLineGroup"),
        ("CISCO-CAS-IF-MIB", "ccasStaGroup"),
        ("CISCO-CAS-IF-MIB", "ccasCustomABCDGroup"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceGroup"),
        ("CISCO-CAS-IF-MIB", "ccasChannelInfoGroup"),
        ("CISCO-CAS-IF-MIB", "ccasXgcpCfgGroup"))
)
if mibBuilder.loadTexts:
    ccasIfMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ccasIfMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco Voice Digital interface MIB")

ccasIfMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 85, 3, 1, 4)
)
ccasIfMIBComplianceRev3.setObjects(
      *(("CISCO-CAS-IF-MIB", "ccasIfDS1Group"),
        ("CISCO-CAS-IF-MIB", "ccasGeneralInfoGroupRev1"),
        ("CISCO-CAS-IF-MIB", "ccasEMGroupRev2"),
        ("CISCO-CAS-IF-MIB", "ccasLineGroup"),
        ("CISCO-CAS-IF-MIB", "ccasStaGroup"),
        ("CISCO-CAS-IF-MIB", "ccasCustomABCDGroup"),
        ("CISCO-CAS-IF-MIB", "ccasVoiceGroup"),
        ("CISCO-CAS-IF-MIB", "ccasChannelInfoGroup"),
        ("CISCO-CAS-IF-MIB", "ccasXgcpCfgGroup"))
)
if mibBuilder.loadTexts:
    ccasIfMIBComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccasIfMIBComplianceRev3.setDescription("The compliance statement for entities which implement the Cisco Voice Digital interface MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CAS-IF-MIB",
    **{"ciscoCasIfMIB": ciscoCasIfMIB,
       "ccasIfObjects": ccasIfObjects,
       "ccasDS1Objects": ccasDS1Objects,
       "ccasDs1IfCfgTable": ccasDs1IfCfgTable,
       "ccasDs1IfCfgEntry": ccasDs1IfCfgEntry,
       "ccasDs1IfCfgDs0ChannelsConfigurable": ccasDs1IfCfgDs0ChannelsConfigurable,
       "ccasGrpObjects": ccasGrpObjects,
       "ccasGrpGeneralObjects": ccasGrpGeneralObjects,
       "ccasGrpCfgTable": ccasGrpCfgTable,
       "ccasGrpCfgEntry": ccasGrpCfgEntry,
       "ccasGrpCfgIndex": ccasGrpCfgIndex,
       "ccasGrpCfgType": ccasGrpCfgType,
       "ccasGrpCfgDs0Channels": ccasGrpCfgDs0Channels,
       "ccasGrpCfgRowStatus": ccasGrpCfgRowStatus,
       "ccasGrpCfgServiceType": ccasGrpCfgServiceType,
       "ccasGrpEMObjects": ccasGrpEMObjects,
       "ccasGrpEMCfgTable": ccasGrpEMCfgTable,
       "ccasGrpEMCfgEntry": ccasGrpEMCfgEntry,
       "ccasGrpEMCfgDialType": ccasGrpEMCfgDialType,
       "ccasGrpEMCfgDnisAni": ccasGrpEMCfgDnisAni,
       "ccasGrpEMCfgLmrMCap": ccasGrpEMCfgLmrMCap,
       "ccasGrpEMCfgLmrECap": ccasGrpEMCfgLmrECap,
       "ccasGrpEMCfgAutoGainControl": ccasGrpEMCfgAutoGainControl,
       "ccasGrpEMTmTable": ccasGrpEMTmTable,
       "ccasGrpEMTmEntry": ccasGrpEMTmEntry,
       "ccasGrpEMTmClearWaitDuration": ccasGrpEMTmClearWaitDuration,
       "ccasGrpEMTmMaxWinkWaitDuration": ccasGrpEMTmMaxWinkWaitDuration,
       "ccasGrpEMTmMaxWinkDuration": ccasGrpEMTmMaxWinkDuration,
       "ccasGrpEMTmDelayStart": ccasGrpEMTmDelayStart,
       "ccasGrpEMTmMaxDelayDuration": ccasGrpEMTmMaxDelayDuration,
       "ccasGrpEMTmMinDelayPulseWidth": ccasGrpEMTmMinDelayPulseWidth,
       "ccasGrpEMTmDigitDuration": ccasGrpEMTmDigitDuration,
       "ccasGrpEMTmInterDigitDuration": ccasGrpEMTmInterDigitDuration,
       "ccasGrpEMTmPulseRate": ccasGrpEMTmPulseRate,
       "ccasGrpEMTmPulseInterDigitDuration": ccasGrpEMTmPulseInterDigitDuration,
       "ccasGrpEMTmVoiceHangover": ccasGrpEMTmVoiceHangover,
       "ccasGrpEMTmLmrTeardown": ccasGrpEMTmLmrTeardown,
       "ccasGrpEMTmPttXmt": ccasGrpEMTmPttXmt,
       "ccasGrpEMTmPttRcv": ccasGrpEMTmPttRcv,
       "ccasGrpEMTmDelayVoice": ccasGrpEMTmDelayVoice,
       "ccasGrpLineObjects": ccasGrpLineObjects,
       "ccasGrpLineCfgTable": ccasGrpLineCfgTable,
       "ccasGrpLineCfgEntry": ccasGrpLineCfgEntry,
       "ccasGrpLineCfgNumberRings": ccasGrpLineCfgNumberRings,
       "ccasGrpLineCfgSupDisconnect": ccasGrpLineCfgSupDisconnect,
       "ccasGrpLineCfgDialType": ccasGrpLineCfgDialType,
       "ccasGrpLineTmTable": ccasGrpLineTmTable,
       "ccasGrpLineTmEntry": ccasGrpLineTmEntry,
       "ccasGrpLineTmDigitDuration": ccasGrpLineTmDigitDuration,
       "ccasGrpLineTmInterDigitDuration": ccasGrpLineTmInterDigitDuration,
       "ccasGrpLineTmPulseRate": ccasGrpLineTmPulseRate,
       "ccasGrpLineTmPulseInterDigitDuration": ccasGrpLineTmPulseInterDigitDuration,
       "ccasGrpStaObjects": ccasGrpStaObjects,
       "ccasGrpStaCfgTable": ccasGrpStaCfgTable,
       "ccasGrpStaCfgEntry": ccasGrpStaCfgEntry,
       "ccasGrpStaCfgNumberRings": ccasGrpStaCfgNumberRings,
       "ccasGrpStaCfgDialType": ccasGrpStaCfgDialType,
       "ccasGrpStaTmTable": ccasGrpStaTmTable,
       "ccasGrpStaTmEntry": ccasGrpStaTmEntry,
       "ccasGrpStaTmDigitDuration": ccasGrpStaTmDigitDuration,
       "ccasGrpStaTmInterDigitDuration": ccasGrpStaTmInterDigitDuration,
       "ccasGrpStaTmPulseRate": ccasGrpStaTmPulseRate,
       "ccasGrpStaTmPulseInterDigitDuration": ccasGrpStaTmPulseInterDigitDuration,
       "ccasGrpABCDObjects": ccasGrpABCDObjects,
       "ccasGrpABCDCfgTable": ccasGrpABCDCfgTable,
       "ccasGrpABCDCfgEntry": ccasGrpABCDCfgEntry,
       "ccasGrpABCDCfgInvertBits": ccasGrpABCDCfgInvertBits,
       "ccasGrpABCDCfgUnusedBits": ccasGrpABCDCfgUnusedBits,
       "ccasChannelObjects": ccasChannelObjects,
       "ccasChannelCfgTable": ccasChannelCfgTable,
       "ccasChannelCfgEntry": ccasChannelCfgEntry,
       "ccasChannelCfgDS1IfIndex": ccasChannelCfgDS1IfIndex,
       "ccasChannelCfgGroup": ccasChannelCfgGroup,
       "ccasChannelCfgTimeSlot": ccasChannelCfgTimeSlot,
       "ccasChannelCfgBusyOut": ccasChannelCfgBusyOut,
       "ccasChannelStatusTable": ccasChannelStatusTable,
       "ccasChannelStatusEntry": ccasChannelStatusEntry,
       "ccasChannelStatusRecvSignalBits": ccasChannelStatusRecvSignalBits,
       "ccasChannelStatusBusyOut": ccasChannelStatusBusyOut,
       "ccasChannelStatusInfoType": ccasChannelStatusInfoType,
       "ccasChannelStatusXmitSignalBits": ccasChannelStatusXmitSignalBits,
       "ccasVoiceCfgObjects": ccasVoiceCfgObjects,
       "ccasVoiceCfgTable": ccasVoiceCfgTable,
       "ccasVoiceCfgEntry": ccasVoiceCfgEntry,
       "ccasVoiceCfgNoiseRegEnable": ccasVoiceCfgNoiseRegEnable,
       "ccasVoiceCfgNonLinearProcEnable": ccasVoiceCfgNonLinearProcEnable,
       "ccasVoiceCfgMusicOnHoldThreshold": ccasVoiceCfgMusicOnHoldThreshold,
       "ccasVoiceCfgInGain": ccasVoiceCfgInGain,
       "ccasVoiceCfgOutAttn": ccasVoiceCfgOutAttn,
       "ccasVoiceCfgEchoCancelEnable": ccasVoiceCfgEchoCancelEnable,
       "ccasVoiceCfgEchoCancelCoverage": ccasVoiceCfgEchoCancelCoverage,
       "ccasVoiceCfgConnectionMode": ccasVoiceCfgConnectionMode,
       "ccasVoiceCfgConnectionNumber": ccasVoiceCfgConnectionNumber,
       "ccasVoiceCfgInitialDigitTimeOut": ccasVoiceCfgInitialDigitTimeOut,
       "ccasVoiceCfgInterDigitTimeOut": ccasVoiceCfgInterDigitTimeOut,
       "ccasVoiceCfgRegionalTone": ccasVoiceCfgRegionalTone,
       "ccasXgcpCfgObjects": ccasXgcpCfgObjects,
       "ccasXgcpCfgTable": ccasXgcpCfgTable,
       "ccasXgcpCfgEntry": ccasXgcpCfgEntry,
       "ccasXgcpCfgCotToneCo1": ccasXgcpCfgCotToneCo1,
       "ccasXgcpCfgCotToneCo2": ccasXgcpCfgCotToneCo2,
       "ccasIfMIBConformance": ccasIfMIBConformance,
       "ccasIfMIBCompliances": ccasIfMIBCompliances,
       "ccasIfMIBCompliance": ccasIfMIBCompliance,
       "ccasIfMIBComplianceRev1": ccasIfMIBComplianceRev1,
       "ccasIfMIBComplianceRev2": ccasIfMIBComplianceRev2,
       "ccasIfMIBComplianceRev3": ccasIfMIBComplianceRev3,
       "ccasIfMIBGroups": ccasIfMIBGroups,
       "ccasIfDS1Group": ccasIfDS1Group,
       "ccasGeneralInfoGroup": ccasGeneralInfoGroup,
       "ccasEMGroup": ccasEMGroup,
       "ccasLineGroup": ccasLineGroup,
       "ccasStaGroup": ccasStaGroup,
       "ccasCustomABCDGroup": ccasCustomABCDGroup,
       "ccasVoiceGroup": ccasVoiceGroup,
       "ccasGeneralInfoGroupRev1": ccasGeneralInfoGroupRev1,
       "ccasChannelInfoGroup": ccasChannelInfoGroup,
       "ccasXgcpCfgGroup": ccasXgcpCfgGroup,
       "ccasEMGroupRev1": ccasEMGroupRev1,
       "ccasEMGroupRev2": ccasEMGroupRev2}
)
