# SNMP MIB module (ETHER-WIS) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ETHER-WIS.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:29:36 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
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
 iso,
 transmission) = mibBuilder.importSymbols(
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
    "iso",
    "transmission")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")

(sonetFarEndLineStuff2,
 sonetFarEndPathStuff2,
 sonetLineStuff2,
 sonetMediumCircuitIdentifier,
 sonetMediumLineCoding,
 sonetMediumLineType,
 sonetMediumLoopbackConfig,
 sonetMediumStuff2,
 sonetMediumType,
 sonetPathCurrentWidth,
 sonetPathStuff2,
 sonetSESthresholdSet,
 sonetSectionStuff2) = mibBuilder.importSymbols(
    "SONET-MIB",
    "sonetFarEndLineStuff2",
    "sonetFarEndPathStuff2",
    "sonetLineStuff2",
    "sonetMediumCircuitIdentifier",
    "sonetMediumLineCoding",
    "sonetMediumLineType",
    "sonetMediumLoopbackConfig",
    "sonetMediumStuff2",
    "sonetMediumType",
    "sonetPathCurrentWidth",
    "sonetPathStuff2",
    "sonetSESthresholdSet",
    "sonetSectionStuff2")


# MODULE-IDENTITY

etherWisMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 134)
)
if mibBuilder.loadTexts:
    etherWisMIB.setRevisions(
        ("2003-09-19 00:00",)
    )
if mibBuilder.loadTexts:
    etherWisMIB.setLastUpdated("200309190000Z")
if mibBuilder.loadTexts:
    etherWisMIB.setOrganization("IETF Ethernet Interfaces and Hub MIB Working Group")
if mibBuilder.loadTexts:
    etherWisMIB.setContactInfo("WG charter: http://www.ietf.org/html.charters/hubmib-charter.html Mailing Lists: General Discussion: hubmib@ietf.org To Subscribe: hubmib-request@ietf.org In Body: subscribe your_email_address Chair: Dan Romascanu Postal: Avaya Inc. Atidim Technology Park, Bldg. 3 Tel Aviv 61131 Israel Tel: +972 3 645 8414 E-mail: dromasca@avaya.com Editor: C. M. Heard Postal: 600 Rainbow Dr. #141 Mountain View, CA 94041-2542 USA Tel: +1 650-964-8391 E-mail: heard@pobox.com")
if mibBuilder.loadTexts:
    etherWisMIB.setDescription("The objects in this MIB module are used in conjunction with objects in the SONET-MIB and the MAU-MIB to manage the Ethernet WAN Interface Sublayer (WIS). The following reference is used throughout this MIB module: [IEEE 802.3 Std] refers to: IEEE Std 802.3, 2000 Edition: 'IEEE Standard for Information technology - Telecommunications and information exchange between systems - Local and metropolitan area networks - Specific requirements - Part 3: Carrier sense multiple access with collision detection (CSMA/CD) access method and physical layer specifications', as amended by IEEE Std 802.3ae-2002, 'IEEE Standard for Carrier Sense Multiple Access with Collision Detection (CSMA/CD) Access Method and Physical Layer Specifications - Media Access Control (MAC) Parameters, Physical Layer and Management Parameters for 10 Gb/s Operation', 30 August 2002. Of particular interest are Clause 50, 'WAN Interface Sublayer (WIS), type 10GBASE-W', Clause 30, '10Mb/s, 100Mb/s, 1000Mb/s, and 10Gb/s MAC Control, and Link Aggregation Management', and Clause 45, 'Management Data Input/Output (MDIO) Interface'. Copyright (C) The Internet Society (2003). This version of this MIB module is part of RFC 3637; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_EtherWisObjects_ObjectIdentity = ObjectIdentity
etherWisObjects = _EtherWisObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 134, 1)
)
_EtherWisDevice_ObjectIdentity = ObjectIdentity
etherWisDevice = _EtherWisDevice_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 134, 1, 1)
)
_EtherWisDeviceTable_Object = MibTable
etherWisDeviceTable = _EtherWisDeviceTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 1, 1, 1)
)
if mibBuilder.loadTexts:
    etherWisDeviceTable.setStatus("current")
if mibBuilder.loadTexts:
    etherWisDeviceTable.setDescription("The table for Ethernet WIS devices")
_EtherWisDeviceEntry_Object = MibTableRow
etherWisDeviceEntry = _EtherWisDeviceEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 1, 1, 1, 1)
)
etherWisDeviceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    etherWisDeviceEntry.setStatus("current")
if mibBuilder.loadTexts:
    etherWisDeviceEntry.setDescription("An entry in the Ethernet WIS device table. For each instance of this object there MUST be a corresponding instance of sonetMediumEntry.")


class _EtherWisDeviceTxTestPatternMode_Type(Integer32):
    """Custom type etherWisDeviceTxTestPatternMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("squareWave", 2),
          ("prbs31", 3),
          ("mixedFrequency", 4))
    )


_EtherWisDeviceTxTestPatternMode_Type.__name__ = "Integer32"
_EtherWisDeviceTxTestPatternMode_Object = MibTableColumn
etherWisDeviceTxTestPatternMode = _EtherWisDeviceTxTestPatternMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 1, 1, 1, 1, 1),
    _EtherWisDeviceTxTestPatternMode_Type()
)
etherWisDeviceTxTestPatternMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    etherWisDeviceTxTestPatternMode.setStatus("current")
if mibBuilder.loadTexts:
    etherWisDeviceTxTestPatternMode.setReference("[IEEE 802.3 Std.], 50.3.8, WIS test pattern generator and checker, 45.2.2.6, 10G WIS control 2 register (2.7), and 45.2.2.7.2, PRBS31 pattern testing ability (2.8.1).")
if mibBuilder.loadTexts:
    etherWisDeviceTxTestPatternMode.setDescription("This variable controls the transmit test pattern mode. The value none(1) puts the the WIS transmit path into the normal operating mode. The value squareWave(2) puts the WIS transmit path into the square wave test pattern mode described in [IEEE 802.3 Std.] subclause 50.3.8.1. The value prbs31(3) puts the WIS transmit path into the PRBS31 test pattern mode described in [IEEE 802.3 Std.] subclause 50.3.8.2. The value mixedFrequency(4) puts the WIS transmit path into the mixed frequency test pattern mode described in [IEEE 802.3 Std.] subclause 50.3.8.3. Any attempt to set this object to a value other than none(1) when the corresponding instance of ifAdminStatus has the value up(1) MUST be rejected with the error inconsistentValue, and any attempt to set the corresponding instance of ifAdminStatus to the value up(1) when an instance of this object has a value other than none(1) MUST be rejected with the error inconsistentValue.")


class _EtherWisDeviceRxTestPatternMode_Type(Integer32):
    """Custom type etherWisDeviceRxTestPatternMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("prbs31", 3),
          ("mixedFrequency", 4))
    )


_EtherWisDeviceRxTestPatternMode_Type.__name__ = "Integer32"
_EtherWisDeviceRxTestPatternMode_Object = MibTableColumn
etherWisDeviceRxTestPatternMode = _EtherWisDeviceRxTestPatternMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 1, 1, 1, 1, 2),
    _EtherWisDeviceRxTestPatternMode_Type()
)
etherWisDeviceRxTestPatternMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    etherWisDeviceRxTestPatternMode.setStatus("current")
if mibBuilder.loadTexts:
    etherWisDeviceRxTestPatternMode.setReference("[IEEE 802.3 Std.], 50.3.8, WIS test pattern generator and checker, 45.2.2.6, 10G WIS control 2 register (2.7), and 45.2.2.7.2, PRBS31 pattern testing ability (2.8.1).")
if mibBuilder.loadTexts:
    etherWisDeviceRxTestPatternMode.setDescription("This variable controls the receive test pattern mode. The value none(1) puts the the WIS receive path into the normal operating mode. The value prbs31(3) puts the WIS receive path into the PRBS31 test pattern mode described in [IEEE 802.3 Std.] subclause 50.3.8.2. The value mixedFrequency(4) puts the WIS receive path into the mixed frequency test pattern mode described in [IEEE 802.3 Std.] subclause 50.3.8.3. Any attempt to set this object to a value other than none(1) when the corresponding instance of ifAdminStatus has the value up(1) MUST be rejected with the error inconsistentValue, and any attempt to set the corresponding instance of ifAdminStatus to the value up(1) when an instance of this object has a value other than none(1) MUST be rejected with the error inconsistentValue.")


class _EtherWisDeviceRxTestPatternErrors_Type(Gauge32):
    """Custom type etherWisDeviceRxTestPatternErrors based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_EtherWisDeviceRxTestPatternErrors_Type.__name__ = "Gauge32"
_EtherWisDeviceRxTestPatternErrors_Object = MibTableColumn
etherWisDeviceRxTestPatternErrors = _EtherWisDeviceRxTestPatternErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 1, 1, 1, 1, 3),
    _EtherWisDeviceRxTestPatternErrors_Type()
)
etherWisDeviceRxTestPatternErrors.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    etherWisDeviceRxTestPatternErrors.setStatus("current")
if mibBuilder.loadTexts:
    etherWisDeviceRxTestPatternErrors.setReference("[IEEE 802.3 Std.], 50.3.8, WIS test pattern generator and checker, 45.2.2.7.2, PRBS31 pattern testing ability (2.8.1), and 45.2.2.8, 10G WIS test pattern error counter register (2.9).")
if mibBuilder.loadTexts:
    etherWisDeviceRxTestPatternErrors.setDescription("This object counts the number of errors detected when the WIS receive path is operating in the PRBS31 test pattern mode. It is reset to zero when the WIS receive path initially enters that mode, and it increments each time the PRBS pattern checker detects an error as described in [IEEE 802.3 Std.] subclause 50.3.8.2 unless its value is 65535, in which case it remains unchanged. This object is writeable so that it may be reset upon explicit request of a command generator application while the WIS receive path continues to operate in PRBS31 test pattern mode.")
_EtherWisSection_ObjectIdentity = ObjectIdentity
etherWisSection = _EtherWisSection_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 134, 1, 2)
)
_EtherWisSectionCurrentTable_Object = MibTable
etherWisSectionCurrentTable = _EtherWisSectionCurrentTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 1, 2, 1)
)
if mibBuilder.loadTexts:
    etherWisSectionCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    etherWisSectionCurrentTable.setDescription("The table for the current state of Ethernet WIS sections.")
_EtherWisSectionCurrentEntry_Object = MibTableRow
etherWisSectionCurrentEntry = _EtherWisSectionCurrentEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 1, 2, 1, 1)
)
etherWisSectionCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    etherWisSectionCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    etherWisSectionCurrentEntry.setDescription("An entry in the etherWisSectionCurrentTable. For each instance of this object there MUST be a corresponding instance of sonetSectionCurrentEntry.")


class _EtherWisSectionCurrentJ0Transmitted_Type(OctetString):
    """Custom type etherWisSectionCurrentJ0Transmitted based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_EtherWisSectionCurrentJ0Transmitted_Type.__name__ = "OctetString"
_EtherWisSectionCurrentJ0Transmitted_Object = MibTableColumn
etherWisSectionCurrentJ0Transmitted = _EtherWisSectionCurrentJ0Transmitted_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 1, 2, 1, 1, 1),
    _EtherWisSectionCurrentJ0Transmitted_Type()
)
etherWisSectionCurrentJ0Transmitted.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    etherWisSectionCurrentJ0Transmitted.setStatus("current")
if mibBuilder.loadTexts:
    etherWisSectionCurrentJ0Transmitted.setReference("[IEEE 802.3 Std.], 30.8.1.1.8, aJ0ValueTX.")
if mibBuilder.loadTexts:
    etherWisSectionCurrentJ0Transmitted.setDescription("This is the 16-octet section trace message that is transmitted in the J0 byte. The value SHOULD be '89'h followed by fifteen octets of '00'h (or some cyclic shift thereof) when the section trace function is not used, and the implementation SHOULD use that value (or a cyclic shift thereof) as a default if no other value has been set.")


class _EtherWisSectionCurrentJ0Received_Type(OctetString):
    """Custom type etherWisSectionCurrentJ0Received based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_EtherWisSectionCurrentJ0Received_Type.__name__ = "OctetString"
_EtherWisSectionCurrentJ0Received_Object = MibTableColumn
etherWisSectionCurrentJ0Received = _EtherWisSectionCurrentJ0Received_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 1, 2, 1, 1, 2),
    _EtherWisSectionCurrentJ0Received_Type()
)
etherWisSectionCurrentJ0Received.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherWisSectionCurrentJ0Received.setStatus("current")
if mibBuilder.loadTexts:
    etherWisSectionCurrentJ0Received.setReference("[IEEE 802.3 Std.], 30.8.1.1.9, aJ0ValueRX.")
if mibBuilder.loadTexts:
    etherWisSectionCurrentJ0Received.setDescription("This is the 16-octet section trace message that was most recently received in the J0 byte.")
_EtherWisObjectsPath_ObjectIdentity = ObjectIdentity
etherWisObjectsPath = _EtherWisObjectsPath_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 134, 2)
)
_EtherWisPath_ObjectIdentity = ObjectIdentity
etherWisPath = _EtherWisPath_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 134, 2, 1)
)
_EtherWisPathCurrentTable_Object = MibTable
etherWisPathCurrentTable = _EtherWisPathCurrentTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 2, 1, 1)
)
if mibBuilder.loadTexts:
    etherWisPathCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    etherWisPathCurrentTable.setDescription("The table for the current state of Ethernet WIS paths.")
_EtherWisPathCurrentEntry_Object = MibTableRow
etherWisPathCurrentEntry = _EtherWisPathCurrentEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 2, 1, 1, 1)
)
etherWisPathCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    etherWisPathCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    etherWisPathCurrentEntry.setDescription("An entry in the etherWisPathCurrentTable. For each instance of this object there MUST be a corresponding instance of sonetPathCurrentEntry.")


class _EtherWisPathCurrentStatus_Type(Bits):
    """Custom type etherWisPathCurrentStatus based on Bits"""
    namedValues = NamedValues(
        *(("etherWisPathLOP", 0),
          ("etherWisPathAIS", 1),
          ("etherWisPathPLM", 2),
          ("etherWisPathLCD", 3))
    )

_EtherWisPathCurrentStatus_Type.__name__ = "Bits"
_EtherWisPathCurrentStatus_Object = MibTableColumn
etherWisPathCurrentStatus = _EtherWisPathCurrentStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 2, 1, 1, 1, 1),
    _EtherWisPathCurrentStatus_Type()
)
etherWisPathCurrentStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherWisPathCurrentStatus.setStatus("current")
if mibBuilder.loadTexts:
    etherWisPathCurrentStatus.setReference("[IEEE 802.3 Std.], 30.8.1.1.18, aPathStatus.")
if mibBuilder.loadTexts:
    etherWisPathCurrentStatus.setDescription("This variable indicates the current status of the path payload with a bit map that can indicate multiple defects at once. The bit positions are assigned as follows: etherWisPathLOP(0) This bit is set to indicate that an LOP-P (Loss of Pointer - Path) defect is being experienced. Note: when this bit is set, sonetPathSTSLOP MUST be set in the corresponding instance of sonetPathCurrentStatus. etherWisPathAIS(1) This bit is set to indicate that an AIS-P (Alarm Indication Signal - Path) defect is being experienced. Note: when this bit is set, sonetPathSTSAIS MUST be set in the corresponding instance of sonetPathCurrentStatus. etherWisPathPLM(1) This bit is set to indicate that a PLM-P (Payload Label Mismatch - Path) defect is being experienced. Note: when this bit is set, sonetPathSignalLabelMismatch MUST be set in the corresponding instance of sonetPathCurrentStatus. etherWisPathLCD(3) This bit is set to indicate that an LCD-P (Loss of Codegroup Delination - Path) defect is being experienced. Since this defect is detected by the PCS and not by the path layer itself, there is no corresponding bit in sonetPathCurrentStatus.")


class _EtherWisPathCurrentJ1Transmitted_Type(OctetString):
    """Custom type etherWisPathCurrentJ1Transmitted based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_EtherWisPathCurrentJ1Transmitted_Type.__name__ = "OctetString"
_EtherWisPathCurrentJ1Transmitted_Object = MibTableColumn
etherWisPathCurrentJ1Transmitted = _EtherWisPathCurrentJ1Transmitted_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 2, 1, 1, 1, 2),
    _EtherWisPathCurrentJ1Transmitted_Type()
)
etherWisPathCurrentJ1Transmitted.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    etherWisPathCurrentJ1Transmitted.setStatus("current")
if mibBuilder.loadTexts:
    etherWisPathCurrentJ1Transmitted.setReference("[IEEE 802.3 Std.], 30.8.1.1.23, aJ1ValueTX.")
if mibBuilder.loadTexts:
    etherWisPathCurrentJ1Transmitted.setDescription("This is the 16-octet path trace message that is transmitted in the J1 byte. The value SHOULD be '89'h followed by fifteen octets of '00'h (or some cyclic shift thereof) when the path trace function is not used, and the implementation SHOULD use that value (or a cyclic shift thereof) as a default if no other value has been set.")


class _EtherWisPathCurrentJ1Received_Type(OctetString):
    """Custom type etherWisPathCurrentJ1Received based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_EtherWisPathCurrentJ1Received_Type.__name__ = "OctetString"
_EtherWisPathCurrentJ1Received_Object = MibTableColumn
etherWisPathCurrentJ1Received = _EtherWisPathCurrentJ1Received_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 2, 1, 1, 1, 3),
    _EtherWisPathCurrentJ1Received_Type()
)
etherWisPathCurrentJ1Received.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherWisPathCurrentJ1Received.setStatus("current")
if mibBuilder.loadTexts:
    etherWisPathCurrentJ1Received.setReference("[IEEE 802.3 Std.], 30.8.1.1.24, aJ1ValueRX.")
if mibBuilder.loadTexts:
    etherWisPathCurrentJ1Received.setDescription("This is the 16-octet path trace message that was most recently received in the J1 byte.")
_EtherWisFarEndPath_ObjectIdentity = ObjectIdentity
etherWisFarEndPath = _EtherWisFarEndPath_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 134, 2, 2)
)
_EtherWisFarEndPathCurrentTable_Object = MibTable
etherWisFarEndPathCurrentTable = _EtherWisFarEndPathCurrentTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 2, 2, 1)
)
if mibBuilder.loadTexts:
    etherWisFarEndPathCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    etherWisFarEndPathCurrentTable.setDescription("The table for the current far-end state of Ethernet WIS paths.")
_EtherWisFarEndPathCurrentEntry_Object = MibTableRow
etherWisFarEndPathCurrentEntry = _EtherWisFarEndPathCurrentEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 2, 2, 1, 1)
)
etherWisFarEndPathCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    etherWisFarEndPathCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    etherWisFarEndPathCurrentEntry.setDescription("An entry in the etherWisFarEndPathCurrentTable. For each instance of this object there MUST be a corresponding instance of sonetFarEndPathCurrentEntry.")


class _EtherWisFarEndPathCurrentStatus_Type(Bits):
    """Custom type etherWisFarEndPathCurrentStatus based on Bits"""
    namedValues = NamedValues(
        *(("etherWisFarEndPayloadDefect", 0),
          ("etherWisFarEndServerDefect", 1))
    )

_EtherWisFarEndPathCurrentStatus_Type.__name__ = "Bits"
_EtherWisFarEndPathCurrentStatus_Object = MibTableColumn
etherWisFarEndPathCurrentStatus = _EtherWisFarEndPathCurrentStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 134, 2, 2, 1, 1, 1),
    _EtherWisFarEndPathCurrentStatus_Type()
)
etherWisFarEndPathCurrentStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    etherWisFarEndPathCurrentStatus.setStatus("current")
if mibBuilder.loadTexts:
    etherWisFarEndPathCurrentStatus.setReference("[IEEE 802.3 Std.], 30.8.1.1.25, aFarEndPathStatus.")
if mibBuilder.loadTexts:
    etherWisFarEndPathCurrentStatus.setDescription("This variable indicates the current status at the far end of the path using a bit map that can indicate multiple defects at once. The bit positions are assigned as follows: etherWisFarEndPayloadDefect(0) A far end payload defect (i.e., far end PLM-P or LCD-P) is currently being signaled in G1 bits 5-7. etherWisFarEndServerDefect(1) A far end server defect (i.e., far end LOP-P or AIS-P) is currently being signaled in G1 bits 5-7. Note: when this bit is set, sonetPathSTSRDI MUST be set in the corresponding instance of sonetPathCurrentStatus.")
_EtherWisConformance_ObjectIdentity = ObjectIdentity
etherWisConformance = _EtherWisConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 134, 3)
)
_EtherWisGroups_ObjectIdentity = ObjectIdentity
etherWisGroups = _EtherWisGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 134, 3, 1)
)
_EtherWisCompliances_ObjectIdentity = ObjectIdentity
etherWisCompliances = _EtherWisCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 134, 3, 2)
)

# Managed Objects groups

etherWisDeviceGroupBasic = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 134, 3, 1, 1)
)
etherWisDeviceGroupBasic.setObjects(
      *(("ETHER-WIS", "etherWisDeviceTxTestPatternMode"),
        ("ETHER-WIS", "etherWisDeviceRxTestPatternMode"))
)
if mibBuilder.loadTexts:
    etherWisDeviceGroupBasic.setStatus("current")
if mibBuilder.loadTexts:
    etherWisDeviceGroupBasic.setDescription("A collection of objects that support test features required of all WIS devices.")

etherWisDeviceGroupExtra = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 134, 3, 1, 2)
)
etherWisDeviceGroupExtra.setObjects(
    ("ETHER-WIS", "etherWisDeviceRxTestPatternErrors")
)
if mibBuilder.loadTexts:
    etherWisDeviceGroupExtra.setStatus("current")
if mibBuilder.loadTexts:
    etherWisDeviceGroupExtra.setDescription("A collection of objects that support optional WIS device test features.")

etherWisSectionGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 134, 3, 1, 3)
)
etherWisSectionGroup.setObjects(
      *(("ETHER-WIS", "etherWisSectionCurrentJ0Transmitted"),
        ("ETHER-WIS", "etherWisSectionCurrentJ0Received"))
)
if mibBuilder.loadTexts:
    etherWisSectionGroup.setStatus("current")
if mibBuilder.loadTexts:
    etherWisSectionGroup.setDescription("A collection of objects that provide required information about a WIS section.")

etherWisPathGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 134, 3, 1, 4)
)
etherWisPathGroup.setObjects(
      *(("ETHER-WIS", "etherWisPathCurrentStatus"),
        ("ETHER-WIS", "etherWisPathCurrentJ1Transmitted"),
        ("ETHER-WIS", "etherWisPathCurrentJ1Received"))
)
if mibBuilder.loadTexts:
    etherWisPathGroup.setStatus("current")
if mibBuilder.loadTexts:
    etherWisPathGroup.setDescription("A collection of objects that provide required information about a WIS path.")

etherWisFarEndPathGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 134, 3, 1, 5)
)
etherWisFarEndPathGroup.setObjects(
    ("ETHER-WIS", "etherWisFarEndPathCurrentStatus")
)
if mibBuilder.loadTexts:
    etherWisFarEndPathGroup.setStatus("current")
if mibBuilder.loadTexts:
    etherWisFarEndPathGroup.setDescription("A collection of objects that provide required information about the far end of a WIS path.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

etherWisCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 134, 3, 2, 1)
)
etherWisCompliance.setObjects(
      *(("ETHER-WIS", "etherWisDeviceGroupBasic"),
        ("ETHER-WIS", "etherWisSectionGroup"),
        ("ETHER-WIS", "etherWisPathGroup"),
        ("ETHER-WIS", "etherWisFarEndPathGroup"),
        ("SONET-MIB", "sonetMediumStuff2"),
        ("SONET-MIB", "sonetSectionStuff2"),
        ("SONET-MIB", "sonetLineStuff2"),
        ("SONET-MIB", "sonetFarEndLineStuff2"),
        ("SONET-MIB", "sonetPathStuff2"),
        ("SONET-MIB", "sonetFarEndPathStuff2"))
)
if mibBuilder.loadTexts:
    etherWisCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    etherWisCompliance.setDescription("The compliance statement for interfaces that include the Ethernet WIS. Compliance with the following external compliance statements is prerequisite: MIB Module Compliance Statement ---------- -------------------- IF-MIB ifCompliance3 IF-INVERTED-STACK-MIB ifInvCompliance EtherLike-MIB dot3Compliance2 MAU-MIB mauModIfCompl3")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ETHER-WIS",
    **{"etherWisMIB": etherWisMIB,
       "etherWisObjects": etherWisObjects,
       "etherWisDevice": etherWisDevice,
       "etherWisDeviceTable": etherWisDeviceTable,
       "etherWisDeviceEntry": etherWisDeviceEntry,
       "etherWisDeviceTxTestPatternMode": etherWisDeviceTxTestPatternMode,
       "etherWisDeviceRxTestPatternMode": etherWisDeviceRxTestPatternMode,
       "etherWisDeviceRxTestPatternErrors": etherWisDeviceRxTestPatternErrors,
       "etherWisSection": etherWisSection,
       "etherWisSectionCurrentTable": etherWisSectionCurrentTable,
       "etherWisSectionCurrentEntry": etherWisSectionCurrentEntry,
       "etherWisSectionCurrentJ0Transmitted": etherWisSectionCurrentJ0Transmitted,
       "etherWisSectionCurrentJ0Received": etherWisSectionCurrentJ0Received,
       "etherWisObjectsPath": etherWisObjectsPath,
       "etherWisPath": etherWisPath,
       "etherWisPathCurrentTable": etherWisPathCurrentTable,
       "etherWisPathCurrentEntry": etherWisPathCurrentEntry,
       "etherWisPathCurrentStatus": etherWisPathCurrentStatus,
       "etherWisPathCurrentJ1Transmitted": etherWisPathCurrentJ1Transmitted,
       "etherWisPathCurrentJ1Received": etherWisPathCurrentJ1Received,
       "etherWisFarEndPath": etherWisFarEndPath,
       "etherWisFarEndPathCurrentTable": etherWisFarEndPathCurrentTable,
       "etherWisFarEndPathCurrentEntry": etherWisFarEndPathCurrentEntry,
       "etherWisFarEndPathCurrentStatus": etherWisFarEndPathCurrentStatus,
       "etherWisConformance": etherWisConformance,
       "etherWisGroups": etherWisGroups,
       "etherWisDeviceGroupBasic": etherWisDeviceGroupBasic,
       "etherWisDeviceGroupExtra": etherWisDeviceGroupExtra,
       "etherWisSectionGroup": etherWisSectionGroup,
       "etherWisPathGroup": etherWisPathGroup,
       "etherWisFarEndPathGroup": etherWisFarEndPathGroup,
       "etherWisCompliances": etherWisCompliances,
       "etherWisCompliance": etherWisCompliance}
)
