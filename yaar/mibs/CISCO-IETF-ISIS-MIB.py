# SNMP MIB module (CISCO-IETF-ISIS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-ISIS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:32:43 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(IndexIntegerNextFree,) = mibBuilder.importSymbols(
    "DIFFSERV-MIB",
    "IndexIntegerNextFree")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
    "InetAddressType")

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

ciscoIetfIsisMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118)
)
if mibBuilder.loadTexts:
    ciscoIetfIsisMIB.setRevisions(
        ("2005-08-16 12:00",
         "2005-02-08 12:00")
    )
if mibBuilder.loadTexts:
    ciscoIetfIsisMIB.setLastUpdated("200508161200Z")
if mibBuilder.loadTexts:
    ciscoIetfIsisMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIetfIsisMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-clns@cisco.com")
if mibBuilder.loadTexts:
    ciscoIetfIsisMIB.setDescription("This document describes a management information base for the IS-IS Routing protocol, as described in ISO 10589, when it is used to construct routing tables for IP networks, as described in RFC 1195. This MIB is entirely based upon the IETF draft draft-ietf-isis-wg-mib-16.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiiOSINSAddress(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )

    if mibBuilder.loadTexts:
        description = "OSI Network Service Address, e.g. NSAP, SNPA, or Network Entity Title"


class CiiSystemID(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(6, 6),
    )
    fixed_length = 6

    if mibBuilder.loadTexts:
        description = "A system ID."


class CiiLinkStatePDUID(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(8, 8),
    )

    if mibBuilder.loadTexts:
        description = "A Link State PDU Identifier."


class CiiAdminState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("on", 1),
          ("off", 2))
    )

    if mibBuilder.loadTexts:
        description = "Type used in enabling and disabling a row. Values match those in RFC 2863."


class CiiLSPBuffSize(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(512, 16000),
    )

    if mibBuilder.loadTexts:
        description = "Integer sub range for LSP size."


class CiiLevelState(TextualConvention, Integer32):
    status = "current"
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
        *(("off", 1),
          ("on", 2),
          ("waiting", 3),
          ("overloaded", 4))
    )

    if mibBuilder.loadTexts:
        description = "States of the IS-IS protocol."


class CiiSupportedProtocol(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(129,
              142,
              204)
        )
    )
    namedValues = NamedValues(
        *(("iso8473", 129),
          ("ipV6", 142),
          ("ip", 204))
    )

    if mibBuilder.loadTexts:
        description = "Types of network protocol supported by Integrated IS-IS. The values for ISO8473 and IP are those registered for these protocols in ISO TR9577."


class CiiDefaultMetric(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )

    if mibBuilder.loadTexts:
        description = "Integer sub-range for default metric for single hop. ISO 10589 provides for 4 types of metric. Only the 'default' metric is used in practice."


class CiiWideMetric(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )

    if mibBuilder.loadTexts:
        description = "Wide Metric for IS Neighbors. ISO 10589 provides a 6 bit metric. Traffic Engineering extensions provide 24 bit metrics."


class CiiFullMetric(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Full Metric for IP Routes. Traffic Engineering extensions provide 32 bit metrics."


class CiiMetricType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("internal", 1),
          ("external", 2))
    )

    if mibBuilder.loadTexts:
        description = "Is this an Internal or External Metric?"


class CiiMetricStyle(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("narrow", 1),
          ("wide", 2),
          ("both", 3))
    )

    if mibBuilder.loadTexts:
        description = "Do we use 1195 style Metrics or wide metrics."


class CiiISLevel(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("area", 1),
          ("domain", 2))
    )

    if mibBuilder.loadTexts:
        description = "Identifies a level."


class CiiPDUHeader(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )

    if mibBuilder.loadTexts:
        description = "A block to contain the header from a PDU."


class CiiCircuitID(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(7, 7),
    )

    if mibBuilder.loadTexts:
        description = "ID for a circuit."


class CiiISPriority(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 127),
    )

    if mibBuilder.loadTexts:
        description = "Integer sub-range for IS-IS priority."


class CiiUnsigned16TC(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "An Unsigned32 further restricted to 16 Bits. Note that the ASN.1 BER encoding may still require 24 Bits for some values."


class CiiUnsigned8TC(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "An Unsigned32 further restricted to 8 Bits. Note that the ASN.1 BER encoding may still require 16 Bits for some values."


# MIB Managed Objects in the order of their OIDs

_CiscoIetfIsisMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIetfIsisMIBNotifs = _CiscoIetfIsisMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0)
)
_CiscoIetfIsisMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIetfIsisMIBObjects = _CiscoIetfIsisMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1)
)
_CiiSystem_ObjectIdentity = ObjectIdentity
ciiSystem = _CiiSystem_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1)
)
_CiiSysObject_ObjectIdentity = ObjectIdentity
ciiSysObject = _CiiSysObject_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 1)
)


class _CiiSysVersion_Type(Integer32):
    """Custom type ciiSysVersion based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("one", 1))
    )


_CiiSysVersion_Type.__name__ = "Integer32"
_CiiSysVersion_Object = MibScalar
ciiSysVersion = _CiiSysVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 1, 1),
    _CiiSysVersion_Type()
)
ciiSysVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiSysVersion.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysVersion.setReference("{ISIS.aoi version (1)}")
if mibBuilder.loadTexts:
    ciiSysVersion.setDescription("The version number of the IS-IS protocol that is implemented.")


class _CiiSysType_Type(Integer32):
    """Custom type ciiSysType based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("level1IS", 1),
          ("level2IS", 2),
          ("level1L2IS", 3))
    )


_CiiSysType_Type.__name__ = "Integer32"
_CiiSysType_Object = MibScalar
ciiSysType = _CiiSysType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 1, 2),
    _CiiSysType_Type()
)
ciiSysType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysType.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysType.setReference("{ISIS.aoi iSType (2)}")
if mibBuilder.loadTexts:
    ciiSysType.setDescription("At which levels is the Intermediate System running? This object follows the replaceOnlyWhileDisabled behavior.")
_CiiSysID_Type = CiiSystemID
_CiiSysID_Object = MibScalar
ciiSysID = _CiiSysID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 1, 3),
    _CiiSysID_Type()
)
ciiSysID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysID.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysID.setReference("{ISIS.aoi systemId (119)}")
if mibBuilder.loadTexts:
    ciiSysID.setDescription("The ID for this Intermediate System. This value is appended to each of the area addresses to form the Network Entity Titles. The derivation of a value for this object is implementation-specific. Some implementations may automatically assign values and not permit an SNMP write, while others may require the value to be set manually.")


class _CiiSysMaxPathSplits_Type(Integer32):
    """Custom type ciiSysMaxPathSplits based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CiiSysMaxPathSplits_Type.__name__ = "Integer32"
_CiiSysMaxPathSplits_Object = MibScalar
ciiSysMaxPathSplits = _CiiSysMaxPathSplits_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 1, 4),
    _CiiSysMaxPathSplits_Type()
)
ciiSysMaxPathSplits.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysMaxPathSplits.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysMaxPathSplits.setReference("{ISIS.aoi maximumPathSplits (3)}")
if mibBuilder.loadTexts:
    ciiSysMaxPathSplits.setDescription("Maximum number of paths with equal routing metric value which it is permitted to split between. This object follows the replaceOnlyWhileDisabled behavior.")


class _CiiSysMaxLSPGenInt_Type(Integer32):
    """Custom type ciiSysMaxLSPGenInt based on Integer32"""
    defaultValue = 900

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65235),
    )


_CiiSysMaxLSPGenInt_Type.__name__ = "Integer32"
_CiiSysMaxLSPGenInt_Object = MibScalar
ciiSysMaxLSPGenInt = _CiiSysMaxLSPGenInt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 1, 5),
    _CiiSysMaxLSPGenInt_Type()
)
ciiSysMaxLSPGenInt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysMaxLSPGenInt.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysMaxLSPGenInt.setUnits("seconds")
if mibBuilder.loadTexts:
    ciiSysMaxLSPGenInt.setReference("{ISIS.aoi maximumLSPGenerationInterval (6)}")
if mibBuilder.loadTexts:
    ciiSysMaxLSPGenInt.setDescription("Maximum interval, in seconds, between generated LSPs by this Intermediate System. This object follows the resettingTimer behavior. The value must be greater than any value configured for ciiSysLevelMinLSPGenInt, and should be at least 300 seconds less than ciiSysMaxAge.")


class _CiiSysPollESHelloRate_Type(CiiUnsigned16TC):
    """Custom type ciiSysPollESHelloRate based on CiiUnsigned16TC"""
    defaultValue = 50

    subtypeSpec = CiiUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiiSysPollESHelloRate_Type.__name__ = "CiiUnsigned16TC"
_CiiSysPollESHelloRate_Object = MibScalar
ciiSysPollESHelloRate = _CiiSysPollESHelloRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 1, 6),
    _CiiSysPollESHelloRate_Type()
)
ciiSysPollESHelloRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysPollESHelloRate.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysPollESHelloRate.setUnits("seconds")
if mibBuilder.loadTexts:
    ciiSysPollESHelloRate.setReference("{ISIS.aoi pollESHelloRate (13)}")
if mibBuilder.loadTexts:
    ciiSysPollESHelloRate.setDescription("The value, in seconds, to be used for the suggested ES configuration timer in ISH PDUs when soliciting the ES configuration.")


class _CiiSysWaitTime_Type(CiiUnsigned16TC):
    """Custom type ciiSysWaitTime based on CiiUnsigned16TC"""
    defaultValue = 60

    subtypeSpec = CiiUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiiSysWaitTime_Type.__name__ = "CiiUnsigned16TC"
_CiiSysWaitTime_Object = MibScalar
ciiSysWaitTime = _CiiSysWaitTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 1, 7),
    _CiiSysWaitTime_Type()
)
ciiSysWaitTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysWaitTime.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysWaitTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ciiSysWaitTime.setReference("{ISIS.aoi waitingTime (15)}")
if mibBuilder.loadTexts:
    ciiSysWaitTime.setDescription("Number of seconds to delay in 'waiting' state before entering 'on' state. This object follows the resettingTimer behavior.")


class _CiiSysAdminState_Type(CiiAdminState):
    """Custom type ciiSysAdminState based on CiiAdminState"""
    defaultValue = 2


_CiiSysAdminState_Type.__name__ = "CiiAdminState"
_CiiSysAdminState_Object = MibScalar
ciiSysAdminState = _CiiSysAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 1, 8),
    _CiiSysAdminState_Type()
)
ciiSysAdminState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysAdminState.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysAdminState.setDescription("The administrative state of this Intermediate System. Setting this object to the value 'on' when its current value is 'off' enables the Intermediate System.")


class _CiiSysL2toL1Leaking_Type(TruthValue):
    """Custom type ciiSysL2toL1Leaking based on TruthValue"""
    defaultValue = 2


_CiiSysL2toL1Leaking_Type.__name__ = "TruthValue"
_CiiSysL2toL1Leaking_Object = MibScalar
ciiSysL2toL1Leaking = _CiiSysL2toL1Leaking_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 1, 9),
    _CiiSysL2toL1Leaking_Type()
)
ciiSysL2toL1Leaking.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysL2toL1Leaking.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysL2toL1Leaking.setDescription("If true, allow the router to leak L2 routes into L1.")


class _CiiSysMaxAge_Type(CiiUnsigned16TC):
    """Custom type ciiSysMaxAge based on CiiUnsigned16TC"""
    defaultValue = 1200

    subtypeSpec = CiiUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(350, 65535),
    )


_CiiSysMaxAge_Type.__name__ = "CiiUnsigned16TC"
_CiiSysMaxAge_Object = MibScalar
ciiSysMaxAge = _CiiSysMaxAge_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 1, 10),
    _CiiSysMaxAge_Type()
)
ciiSysMaxAge.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysMaxAge.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysMaxAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ciiSysMaxAge.setDescription("Value to place in RemainingLifeTime field of the LSPs we generate. This should be at least 300 seconds greater than ciiSysMaxLSPGenInt.")


class _CiiSysReceiveLSPBufferSize_Type(CiiUnsigned16TC):
    """Custom type ciiSysReceiveLSPBufferSize based on CiiUnsigned16TC"""
    defaultValue = 1492

    subtypeSpec = CiiUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1492, 16000),
    )


_CiiSysReceiveLSPBufferSize_Type.__name__ = "CiiUnsigned16TC"
_CiiSysReceiveLSPBufferSize_Object = MibScalar
ciiSysReceiveLSPBufferSize = _CiiSysReceiveLSPBufferSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 1, 11),
    _CiiSysReceiveLSPBufferSize_Type()
)
ciiSysReceiveLSPBufferSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysReceiveLSPBufferSize.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysReceiveLSPBufferSize.setUnits("bytes")
if mibBuilder.loadTexts:
    ciiSysReceiveLSPBufferSize.setDescription("Size of the largest Buffer we are designed or configured to store. This should be at least as big as the maximum ciiSysLevelOrigLSPBuffSize supported by the system. If resources allow, we will store and flood LSPs larger than ciiSysReceiveLSPBufferSize, as this can help avoid problems in networks with different values for ciiSysLevelOrigLSPBuffSize.")
_CiiManAreaAddrTable_Object = MibTable
ciiManAreaAddrTable = _CiiManAreaAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ciiManAreaAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiManAreaAddrTable.setReference("{ISIS.aoi manualAreaAddresses (10)}")
if mibBuilder.loadTexts:
    ciiManAreaAddrTable.setDescription("The set of manual area addresses configured on this Intermediate System.")
_CiiManAreaAddrEntry_Object = MibTableRow
ciiManAreaAddrEntry = _CiiManAreaAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 2, 1)
)
ciiManAreaAddrEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiManAreaAddr"),
)
if mibBuilder.loadTexts:
    ciiManAreaAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiManAreaAddrEntry.setDescription("Each entry contains one area address manually configured on this system")
_CiiManAreaAddr_Type = CiiOSINSAddress
_CiiManAreaAddr_Object = MibTableColumn
ciiManAreaAddr = _CiiManAreaAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 2, 1, 1),
    _CiiManAreaAddr_Type()
)
ciiManAreaAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiManAreaAddr.setStatus("current")
if mibBuilder.loadTexts:
    ciiManAreaAddr.setDescription("A manually configured area address for this system. This object follows the index behavior. Note: an index for the entry {1, {49.0001} active} in this table would be the ordered pair (1, (0x03 0x49 0x00 0x01)), as the length of an Octet string is part of the OID.")
_CiiManAreaAddrExistState_Type = RowStatus
_CiiManAreaAddrExistState_Object = MibTableColumn
ciiManAreaAddrExistState = _CiiManAreaAddrExistState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 2, 1, 2),
    _CiiManAreaAddrExistState_Type()
)
ciiManAreaAddrExistState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiManAreaAddrExistState.setStatus("current")
if mibBuilder.loadTexts:
    ciiManAreaAddrExistState.setDescription("The state of the ciiManAreaAddrEntry. This object follows the Row Status behavior. If the ciiSysAdminState for this Intermediate System is 'on', and an attempt is made to set this object to the value 'destroy' or 'notInService' when this is the only ciiManAreaAddrEntry in state 'active' for this Intermediate System should return inconsistentValue.")
_CiiAreaAddrTable_Object = MibTable
ciiAreaAddrTable = _CiiAreaAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 3)
)
if mibBuilder.loadTexts:
    ciiAreaAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiAreaAddrTable.setReference("{ISIS.aoi areaAddresses (18)}")
if mibBuilder.loadTexts:
    ciiAreaAddrTable.setDescription("The union of the sets of area addresses reported in all Level 1 LSPs with fragment number zero generated by this Intermediate System, or received from other Intermediate Systems which are reachable via Level 1 routing.")
_CiiAreaAddrEntry_Object = MibTableRow
ciiAreaAddrEntry = _CiiAreaAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 3, 1)
)
ciiAreaAddrEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiAreaAddr"),
)
if mibBuilder.loadTexts:
    ciiAreaAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiAreaAddrEntry.setDescription("Each entry contains one area address reported in a Level 1 LSP generated or received by this Intermediate System.")
_CiiAreaAddr_Type = CiiOSINSAddress
_CiiAreaAddr_Object = MibTableColumn
ciiAreaAddr = _CiiAreaAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 3, 1, 1),
    _CiiAreaAddr_Type()
)
ciiAreaAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiAreaAddr.setStatus("current")
if mibBuilder.loadTexts:
    ciiAreaAddr.setDescription("An area address reported in a Level 1 LSP.")
_CiiSysProtSuppTable_Object = MibTable
ciiSysProtSuppTable = _CiiSysProtSuppTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 4)
)
if mibBuilder.loadTexts:
    ciiSysProtSuppTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysProtSuppTable.setDescription("This table contains the manually configured set of protocols supported by this Intermediate System.")
_CiiSysProtSuppEntry_Object = MibTableRow
ciiSysProtSuppEntry = _CiiSysProtSuppEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 4, 1)
)
ciiSysProtSuppEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiSysProtSuppProtocol"),
)
if mibBuilder.loadTexts:
    ciiSysProtSuppEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysProtSuppEntry.setDescription("Each entry contains one protocol supported by this Intermediate System.")
_CiiSysProtSuppProtocol_Type = CiiSupportedProtocol
_CiiSysProtSuppProtocol_Object = MibTableColumn
ciiSysProtSuppProtocol = _CiiSysProtSuppProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 4, 1, 1),
    _CiiSysProtSuppProtocol_Type()
)
ciiSysProtSuppProtocol.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiSysProtSuppProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysProtSuppProtocol.setDescription("One supported protocol. This object follows the index behavior.")
_CiiSysProtSuppExistState_Type = RowStatus
_CiiSysProtSuppExistState_Object = MibTableColumn
ciiSysProtSuppExistState = _CiiSysProtSuppExistState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 4, 1, 2),
    _CiiSysProtSuppExistState_Type()
)
ciiSysProtSuppExistState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiSysProtSuppExistState.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysProtSuppExistState.setDescription("The state of the ciiSysProtSuppEntry. This object follows the RowStatus behavior.")
_CiiSummAddrTable_Object = MibTable
ciiSummAddrTable = _CiiSummAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 5)
)
if mibBuilder.loadTexts:
    ciiSummAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiSummAddrTable.setDescription("The set of IP summary addresses to use in forming summary TLVs originated by this Intermediate System. An administrator may use a summary address to combine and modify IP Reachability announcements. If the Intermediate system can reach any subset of the summary address, the summary address will be announced instead, at the configured metric.")
_CiiSummAddrEntry_Object = MibTableRow
ciiSummAddrEntry = _CiiSummAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 5, 1)
)
ciiSummAddrEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiSummAddressType"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiSummAddress"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiSummAddrPrefixLen"),
)
if mibBuilder.loadTexts:
    ciiSummAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiSummAddrEntry.setDescription("Each entry contains one IP summary address.")
_CiiSummAddressType_Type = InetAddressType
_CiiSummAddressType_Object = MibTableColumn
ciiSummAddressType = _CiiSummAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 5, 1, 1),
    _CiiSummAddressType_Type()
)
ciiSummAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiSummAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ciiSummAddressType.setDescription("The Type of IP address for this summary address. This object follows the index behavior.")


class _CiiSummAddress_Type(InetAddress):
    """Custom type ciiSummAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )


_CiiSummAddress_Type.__name__ = "InetAddress"
_CiiSummAddress_Object = MibTableColumn
ciiSummAddress = _CiiSummAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 5, 1, 2),
    _CiiSummAddress_Type()
)
ciiSummAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiSummAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciiSummAddress.setDescription("The IP Address value for this summary address. This object follows the index behavior.")


class _CiiSummAddrPrefixLen_Type(InetAddressPrefixLength):
    """Custom type ciiSummAddrPrefixLen based on InetAddressPrefixLength"""
    subtypeSpec = InetAddressPrefixLength.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_CiiSummAddrPrefixLen_Type.__name__ = "InetAddressPrefixLength"
_CiiSummAddrPrefixLen_Object = MibTableColumn
ciiSummAddrPrefixLen = _CiiSummAddrPrefixLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 5, 1, 3),
    _CiiSummAddrPrefixLen_Type()
)
ciiSummAddrPrefixLen.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiSummAddrPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    ciiSummAddrPrefixLen.setDescription("The Length of the IP NetMask for this summary address.")
_CiiSummAddrExistState_Type = RowStatus
_CiiSummAddrExistState_Object = MibTableColumn
ciiSummAddrExistState = _CiiSummAddrExistState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 5, 1, 4),
    _CiiSummAddrExistState_Type()
)
ciiSummAddrExistState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiSummAddrExistState.setStatus("current")
if mibBuilder.loadTexts:
    ciiSummAddrExistState.setDescription("The existence state of this summary address. This object follows the row status behavior.")


class _CiiSummAddrMetric_Type(CiiDefaultMetric):
    """Custom type ciiSummAddrMetric based on CiiDefaultMetric"""
    defaultValue = 20


_CiiSummAddrMetric_Type.__name__ = "CiiDefaultMetric"
_CiiSummAddrMetric_Object = MibTableColumn
ciiSummAddrMetric = _CiiSummAddrMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 5, 1, 5),
    _CiiSummAddrMetric_Type()
)
ciiSummAddrMetric.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiSummAddrMetric.setStatus("current")
if mibBuilder.loadTexts:
    ciiSummAddrMetric.setDescription("The metric value to announce this summary address with in LSPs generated by this system.")


class _CiiSummAddrFullMetric_Type(CiiFullMetric):
    """Custom type ciiSummAddrFullMetric based on CiiFullMetric"""
    defaultValue = 20


_CiiSummAddrFullMetric_Type.__name__ = "CiiFullMetric"
_CiiSummAddrFullMetric_Object = MibTableColumn
ciiSummAddrFullMetric = _CiiSummAddrFullMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 5, 1, 6),
    _CiiSummAddrFullMetric_Type()
)
ciiSummAddrFullMetric.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiSummAddrFullMetric.setStatus("current")
if mibBuilder.loadTexts:
    ciiSummAddrFullMetric.setDescription("The wide metric value to announce this summary address with in LSPs generated by this system.")
_CiiRedistributeAddrTable_Object = MibTable
ciiRedistributeAddrTable = _CiiRedistributeAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 6)
)
if mibBuilder.loadTexts:
    ciiRedistributeAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiRedistributeAddrTable.setDescription("This table provides criteria to decide if a route should be leaked from L2 to L1 when Domain Wide Prefix leaking is enabled. Addresses that match the summary mask in the table will be announced at L1 by routers when ciiSysL2toL1Leaking is enabled. Routes that fall into the ranges specified are announced as is, without being summarized. Routes that do not match a summary mask are not announced.")
_CiiRedistributeAddrEntry_Object = MibTableRow
ciiRedistributeAddrEntry = _CiiRedistributeAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 6, 1)
)
ciiRedistributeAddrEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiRedistributeAddrType"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiRedistributeAddrAddress"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiRedistributeAddrPrefixLen"),
)
if mibBuilder.loadTexts:
    ciiRedistributeAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiRedistributeAddrEntry.setDescription("Each entry contains one IP summary address to manage leaking L2 addresses into L1.")
_CiiRedistributeAddrType_Type = InetAddressType
_CiiRedistributeAddrType_Object = MibTableColumn
ciiRedistributeAddrType = _CiiRedistributeAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 6, 1, 1),
    _CiiRedistributeAddrType_Type()
)
ciiRedistributeAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiRedistributeAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciiRedistributeAddrType.setDescription("The Type of IP address for this summary address. This object follows the index behavior.")


class _CiiRedistributeAddrAddress_Type(InetAddress):
    """Custom type ciiRedistributeAddrAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )


_CiiRedistributeAddrAddress_Type.__name__ = "InetAddress"
_CiiRedistributeAddrAddress_Object = MibTableColumn
ciiRedistributeAddrAddress = _CiiRedistributeAddrAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 6, 1, 2),
    _CiiRedistributeAddrAddress_Type()
)
ciiRedistributeAddrAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiRedistributeAddrAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciiRedistributeAddrAddress.setDescription("The IP Address value for this summary address. This object follows the index behavior.")


class _CiiRedistributeAddrPrefixLen_Type(InetAddressPrefixLength):
    """Custom type ciiRedistributeAddrPrefixLen based on InetAddressPrefixLength"""
    subtypeSpec = InetAddressPrefixLength.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_CiiRedistributeAddrPrefixLen_Type.__name__ = "InetAddressPrefixLength"
_CiiRedistributeAddrPrefixLen_Object = MibTableColumn
ciiRedistributeAddrPrefixLen = _CiiRedistributeAddrPrefixLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 6, 1, 3),
    _CiiRedistributeAddrPrefixLen_Type()
)
ciiRedistributeAddrPrefixLen.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiRedistributeAddrPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    ciiRedistributeAddrPrefixLen.setDescription("The Length of the IP NetMask for this summary address.")
_CiiRedistributeAddrExistState_Type = RowStatus
_CiiRedistributeAddrExistState_Object = MibTableColumn
ciiRedistributeAddrExistState = _CiiRedistributeAddrExistState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 6, 1, 4),
    _CiiRedistributeAddrExistState_Type()
)
ciiRedistributeAddrExistState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiRedistributeAddrExistState.setStatus("current")
if mibBuilder.loadTexts:
    ciiRedistributeAddrExistState.setDescription("The existence state of this summary address. This object follows the row status behavior.")
_CiiRouterTable_Object = MibTable
ciiRouterTable = _CiiRouterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 7)
)
if mibBuilder.loadTexts:
    ciiRouterTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiRouterTable.setDescription("The set of hostnames and router ID.")
_CiiRouterEntry_Object = MibTableRow
ciiRouterEntry = _CiiRouterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 7, 1)
)
ciiRouterEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiRouterSysID"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiRouterLevel"),
)
if mibBuilder.loadTexts:
    ciiRouterEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiRouterEntry.setDescription("Each entry tracks information about one peer at one level.")
_CiiRouterSysID_Type = CiiSystemID
_CiiRouterSysID_Object = MibTableColumn
ciiRouterSysID = _CiiRouterSysID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 7, 1, 1),
    _CiiRouterSysID_Type()
)
ciiRouterSysID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiRouterSysID.setStatus("current")
if mibBuilder.loadTexts:
    ciiRouterSysID.setDescription("The System ID of the Router Peer.")
_CiiRouterLevel_Type = CiiISLevel
_CiiRouterLevel_Object = MibTableColumn
ciiRouterLevel = _CiiRouterLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 7, 1, 2),
    _CiiRouterLevel_Type()
)
ciiRouterLevel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiRouterLevel.setStatus("current")
if mibBuilder.loadTexts:
    ciiRouterLevel.setDescription("The level of this Intermediate System.")
_CiiRouterHostName_Type = SnmpAdminString
_CiiRouterHostName_Object = MibTableColumn
ciiRouterHostName = _CiiRouterHostName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 7, 1, 3),
    _CiiRouterHostName_Type()
)
ciiRouterHostName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiRouterHostName.setStatus("current")
if mibBuilder.loadTexts:
    ciiRouterHostName.setDescription("The hostname listed in LSP, or zero-length string if none.")
_CiiRouterID_Type = Unsigned32
_CiiRouterID_Object = MibTableColumn
ciiRouterID = _CiiRouterID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 1, 7, 1, 4),
    _CiiRouterID_Type()
)
ciiRouterID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiRouterID.setStatus("current")
if mibBuilder.loadTexts:
    ciiRouterID.setDescription("The Router ID of the Peer found in LSP, or zero if none.")
_CiiSysLevel_ObjectIdentity = ObjectIdentity
ciiSysLevel = _CiiSysLevel_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 2)
)
_CiiSysLevelTable_Object = MibTable
ciiSysLevelTable = _CiiSysLevelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ciiSysLevelTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysLevelTable.setDescription("Level specific information about the System.")
_CiiSysLevelEntry_Object = MibTableRow
ciiSysLevelEntry = _CiiSysLevelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 2, 1, 1)
)
ciiSysLevelEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiSysLevelIndex"),
)
if mibBuilder.loadTexts:
    ciiSysLevelEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysLevelEntry.setDescription("Describe variables defined for Area or Domain.")


class _CiiSysLevelIndex_Type(Integer32):
    """Custom type ciiSysLevelIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("level1IS", 1),
          ("level2IS", 2))
    )


_CiiSysLevelIndex_Type.__name__ = "Integer32"
_CiiSysLevelIndex_Object = MibTableColumn
ciiSysLevelIndex = _CiiSysLevelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 2, 1, 1, 1),
    _CiiSysLevelIndex_Type()
)
ciiSysLevelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiSysLevelIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysLevelIndex.setDescription("The level that this entry describes.")


class _CiiSysLevelOrigLSPBuffSize_Type(CiiLSPBuffSize):
    """Custom type ciiSysLevelOrigLSPBuffSize based on CiiLSPBuffSize"""
    defaultValue = 1492


_CiiSysLevelOrigLSPBuffSize_Type.__name__ = "CiiLSPBuffSize"
_CiiSysLevelOrigLSPBuffSize_Object = MibTableColumn
ciiSysLevelOrigLSPBuffSize = _CiiSysLevelOrigLSPBuffSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 2, 1, 1, 2),
    _CiiSysLevelOrigLSPBuffSize_Type()
)
ciiSysLevelOrigLSPBuffSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysLevelOrigLSPBuffSize.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysLevelOrigLSPBuffSize.setReference("{ISIS.aoi originatingL1LSPBufferSize (9)}")
if mibBuilder.loadTexts:
    ciiSysLevelOrigLSPBuffSize.setDescription("The maximum size of LSPs and SNPs originated by this Intermediate System at this level. This object follows the replaceOnlyWhileDisabled behavior.")


class _CiiSysLevelMinLSPGenInt_Type(CiiUnsigned16TC):
    """Custom type ciiSysLevelMinLSPGenInt based on CiiUnsigned16TC"""
    defaultValue = 30

    subtypeSpec = CiiUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiiSysLevelMinLSPGenInt_Type.__name__ = "CiiUnsigned16TC"
_CiiSysLevelMinLSPGenInt_Object = MibTableColumn
ciiSysLevelMinLSPGenInt = _CiiSysLevelMinLSPGenInt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 2, 1, 1, 3),
    _CiiSysLevelMinLSPGenInt_Type()
)
ciiSysLevelMinLSPGenInt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysLevelMinLSPGenInt.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysLevelMinLSPGenInt.setUnits("seconds")
if mibBuilder.loadTexts:
    ciiSysLevelMinLSPGenInt.setReference("{ISIS.aoi minimumLSPGenerationInterval (11)}")
if mibBuilder.loadTexts:
    ciiSysLevelMinLSPGenInt.setDescription("Minimum interval, in seconds, between successive generation of LSPs with the same LSPID at this level by this Intermediate System. This object follows the resettingTimer behavior.")
_CiiSysLevelOverloadState_Type = CiiLevelState
_CiiSysLevelOverloadState_Object = MibTableColumn
ciiSysLevelOverloadState = _CiiSysLevelOverloadState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 2, 1, 1, 4),
    _CiiSysLevelOverloadState_Type()
)
ciiSysLevelOverloadState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiSysLevelOverloadState.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysLevelOverloadState.setReference("{ISIS.aoi l1State (17)}")
if mibBuilder.loadTexts:
    ciiSysLevelOverloadState.setDescription("The state of the database at this level. The value 'off' indicates that IS-IS is not active at this level. The value 'on' indicates that IS-IS is active at this level, and not overloaded. The value 'waiting' indicates a database that is low on an essential resource, such as memory. The administrator may force the state to 'overloaded' by setting the object ciiSysLevelSetOverload. If the state is 'waiting' or 'overloaded', we originate LSPs with the Overload bit set.")


class _CiiSysLevelSetOverload_Type(TruthValue):
    """Custom type ciiSysLevelSetOverload based on TruthValue"""
    defaultValue = 2


_CiiSysLevelSetOverload_Type.__name__ = "TruthValue"
_CiiSysLevelSetOverload_Object = MibTableColumn
ciiSysLevelSetOverload = _CiiSysLevelSetOverload_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 2, 1, 1, 5),
    _CiiSysLevelSetOverload_Type()
)
ciiSysLevelSetOverload.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysLevelSetOverload.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysLevelSetOverload.setDescription("Administratively set the overload bit for the level. The overload bit will continue to be set if the implementation runs out of memory, independent of this variable")


class _CiiSysLevelSetOverloadUntil_Type(TimeTicks):
    """Custom type ciiSysLevelSetOverloadUntil based on TimeTicks"""
    defaultValue = 0


_CiiSysLevelSetOverloadUntil_Type.__name__ = "TimeTicks"
_CiiSysLevelSetOverloadUntil_Object = MibTableColumn
ciiSysLevelSetOverloadUntil = _CiiSysLevelSetOverloadUntil_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 2, 1, 1, 6),
    _CiiSysLevelSetOverloadUntil_Type()
)
ciiSysLevelSetOverloadUntil.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysLevelSetOverloadUntil.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysLevelSetOverloadUntil.setDescription("If set, the overload bit should be set, and cleared after sysUpTime exceeds this value.")


class _CiiSysLevelMetricStyle_Type(CiiMetricStyle):
    """Custom type ciiSysLevelMetricStyle based on CiiMetricStyle"""
    defaultValue = 1


_CiiSysLevelMetricStyle_Type.__name__ = "CiiMetricStyle"
_CiiSysLevelMetricStyle_Object = MibTableColumn
ciiSysLevelMetricStyle = _CiiSysLevelMetricStyle_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 2, 1, 1, 7),
    _CiiSysLevelMetricStyle_Type()
)
ciiSysLevelMetricStyle.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysLevelMetricStyle.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysLevelMetricStyle.setDescription("Which style of Metric do we generate in our LSPs at this level? This object follows the replaceOnlyWhileDisabled behavior.")


class _CiiSysLevelSPFConsiders_Type(CiiMetricStyle):
    """Custom type ciiSysLevelSPFConsiders based on CiiMetricStyle"""
    defaultValue = 1


_CiiSysLevelSPFConsiders_Type.__name__ = "CiiMetricStyle"
_CiiSysLevelSPFConsiders_Object = MibTableColumn
ciiSysLevelSPFConsiders = _CiiSysLevelSPFConsiders_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 2, 1, 1, 8),
    _CiiSysLevelSPFConsiders_Type()
)
ciiSysLevelSPFConsiders.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysLevelSPFConsiders.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysLevelSPFConsiders.setDescription("Which style of Metric do we consider in our SPF computation at this level?")


class _CiiSysLevelTEEnabled_Type(TruthValue):
    """Custom type ciiSysLevelTEEnabled based on TruthValue"""
    defaultValue = 2


_CiiSysLevelTEEnabled_Type.__name__ = "TruthValue"
_CiiSysLevelTEEnabled_Object = MibTableColumn
ciiSysLevelTEEnabled = _CiiSysLevelTEEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 2, 1, 1, 9),
    _CiiSysLevelTEEnabled_Type()
)
ciiSysLevelTEEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiSysLevelTEEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysLevelTEEnabled.setDescription("Do we do Traffic Engineering at this level?")
_CiiCirc_ObjectIdentity = ObjectIdentity
ciiCirc = _CiiCirc_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3)
)
_CiiNextCircIndex_Type = IndexIntegerNextFree
_CiiNextCircIndex_Object = MibScalar
ciiNextCircIndex = _CiiNextCircIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 1),
    _CiiNextCircIndex_Type()
)
ciiNextCircIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiNextCircIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciiNextCircIndex.setDescription("This object is used to assign values to ciiCircIndex as described in 'Textual Conventions for SNMPv2'. The network manager reads this object, and then writes the value back as the ciiCircIndex in a SET that creates a new instance of ciiCircEntry. If the SET fails with the code 'inconsistentValue', then the process must be repeated; If the SET succeeds, then the object is incremented, and the new ciiCircEntry is created according to the manager's directions.")
_CiiCircTable_Object = MibTable
ciiCircTable = _CiiCircTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2)
)
if mibBuilder.loadTexts:
    ciiCircTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircTable.setDescription("The table of circuits used by this Intermediate System.")
_CiiCircEntry_Object = MibTableRow
ciiCircEntry = _CiiCircEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1)
)
ciiCircEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiCircIndex"),
)
if mibBuilder.loadTexts:
    ciiCircEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircEntry.setDescription("An ciiCircEntry exists for each circuit used by Integrated IS-IS on this system.")


class _CiiCircIndex_Type(Integer32):
    """Custom type ciiCircIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CiiCircIndex_Type.__name__ = "Integer32"
_CiiCircIndex_Object = MibTableColumn
ciiCircIndex = _CiiCircIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 1),
    _CiiCircIndex_Type()
)
ciiCircIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiCircIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircIndex.setDescription("The identifier of this circuit, unique within the Intermediate System. This object follows the index behavior. This is for SNMP Indexing purposes only and need not have any relation to any protocol value.")
_CiiCircIfIndex_Type = InterfaceIndex
_CiiCircIfIndex_Object = MibTableColumn
ciiCircIfIndex = _CiiCircIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 2),
    _CiiCircIfIndex_Type()
)
ciiCircIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiCircIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircIfIndex.setDescription("The value of ifIndex for the interface to which this circuit corresponds. This object cannot be modified after creation")
_CiiCircIfSubIndex_Type = Integer32
_CiiCircIfSubIndex_Object = MibTableColumn
ciiCircIfSubIndex = _CiiCircIfSubIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 3),
    _CiiCircIfSubIndex_Type()
)
ciiCircIfSubIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiCircIfSubIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircIfSubIndex.setDescription("A specifier for the part of the interface ifIndex to which this circuit corresponds, such as a DLCI or VPI/VCI. This object cannot be modified after creation")


class _CiiCircAdminState_Type(CiiAdminState):
    """Custom type ciiCircAdminState based on CiiAdminState"""
    defaultValue = 2


_CiiCircAdminState_Type.__name__ = "CiiAdminState"
_CiiCircAdminState_Object = MibTableColumn
ciiCircAdminState = _CiiCircAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 4),
    _CiiCircAdminState_Type()
)
ciiCircAdminState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiCircAdminState.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircAdminState.setDescription("The administrative state of the circuit. This object follows the CiiAdminState behavior.")
_CiiCircExistState_Type = RowStatus
_CiiCircExistState_Object = MibTableColumn
ciiCircExistState = _CiiCircExistState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 5),
    _CiiCircExistState_Type()
)
ciiCircExistState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiCircExistState.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircExistState.setDescription("The existence state of this circuit. This object follows the RowStatus behavior. Setting the state to 'notInService' halts the generation and processing of IS-IS protocol PDUs on this circuit. Setting the state to 'destroy' will also erase any configuration associated with the circuit.")


class _CiiCircType_Type(Integer32):
    """Custom type ciiCircType based on Integer32"""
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
        *(("broadcast", 1),
          ("ptToPt", 2),
          ("staticIn", 3),
          ("staticOut", 4),
          ("dA", 5))
    )


_CiiCircType_Type.__name__ = "Integer32"
_CiiCircType_Object = MibTableColumn
ciiCircType = _CiiCircType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 6),
    _CiiCircType_Type()
)
ciiCircType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiCircType.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircType.setReference("{ISIS.aoi type (33)}")
if mibBuilder.loadTexts:
    ciiCircType.setDescription("The type of the circuit. This object follows the replaceOnlyWhileDisabled behavior. The type specified must be compatible with the type of the interface defined by the value of ciiCircIfIndex.")


class _CiiCircExtDomain_Type(TruthValue):
    """Custom type ciiCircExtDomain based on TruthValue"""
    defaultValue = 2


_CiiCircExtDomain_Type.__name__ = "TruthValue"
_CiiCircExtDomain_Object = MibTableColumn
ciiCircExtDomain = _CiiCircExtDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 7),
    _CiiCircExtDomain_Type()
)
ciiCircExtDomain.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiCircExtDomain.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircExtDomain.setReference("{ISIS.aoi externalDomain (46)}")
if mibBuilder.loadTexts:
    ciiCircExtDomain.setDescription("If true, suppress normal transmission of and interpretation of Intra-domain IS-IS PDUs on this circuit.")


class _CiiCircLevel_Type(Integer32):
    """Custom type ciiCircLevel based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("level1", 1),
          ("level2", 2),
          ("level1L2", 3))
    )


_CiiCircLevel_Type.__name__ = "Integer32"
_CiiCircLevel_Object = MibTableColumn
ciiCircLevel = _CiiCircLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 8),
    _CiiCircLevel_Type()
)
ciiCircLevel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiCircLevel.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevel.setDescription("Indicates which type of packets will be sent and accepted on this circuit. The values used will be modified by the settings of ciiSysType. This object follows the replaceOnlyWhileDisabled behavior.")


class _CiiCircPassiveCircuit_Type(TruthValue):
    """Custom type ciiCircPassiveCircuit based on TruthValue"""
    defaultValue = 2


_CiiCircPassiveCircuit_Type.__name__ = "TruthValue"
_CiiCircPassiveCircuit_Object = MibTableColumn
ciiCircPassiveCircuit = _CiiCircPassiveCircuit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 9),
    _CiiCircPassiveCircuit_Type()
)
ciiCircPassiveCircuit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiCircPassiveCircuit.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircPassiveCircuit.setDescription("Should we include this interface in LSPs, even if it is not running the IS-IS Protocol?")


class _CiiCircMeshGroupEnabled_Type(Integer32):
    """Custom type ciiCircMeshGroupEnabled based on Integer32"""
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
        *(("inactive", 1),
          ("blocked", 2),
          ("set", 3))
    )


_CiiCircMeshGroupEnabled_Type.__name__ = "Integer32"
_CiiCircMeshGroupEnabled_Object = MibTableColumn
ciiCircMeshGroupEnabled = _CiiCircMeshGroupEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 10),
    _CiiCircMeshGroupEnabled_Type()
)
ciiCircMeshGroupEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiCircMeshGroupEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircMeshGroupEnabled.setReference("{ RFC 2973 }")
if mibBuilder.loadTexts:
    ciiCircMeshGroupEnabled.setDescription("Is this port a member of a mesh group, or blocked? Circuits in the same mesh group act as a virtual multiaccess network. LSPs seen on one circuit in a mesh group will not be flooded to another circuit in the same mesh group.")
_CiiCircMeshGroup_Type = Unsigned32
_CiiCircMeshGroup_Object = MibTableColumn
ciiCircMeshGroup = _CiiCircMeshGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 11),
    _CiiCircMeshGroup_Type()
)
ciiCircMeshGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiCircMeshGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircMeshGroup.setReference("{ RFC 2973 }")
if mibBuilder.loadTexts:
    ciiCircMeshGroup.setDescription("Circuits in the same mesh group act as a virtual multiaccess network. LSPs seen on one circuit in a mesh group will not be flooded to another circuit in the same mesh group. If ciiCircMeshGroupEnabled is inactive or blocked, this value is ignored.")


class _CiiCircSmallHellos_Type(TruthValue):
    """Custom type ciiCircSmallHellos based on TruthValue"""
    defaultValue = 2


_CiiCircSmallHellos_Type.__name__ = "TruthValue"
_CiiCircSmallHellos_Object = MibTableColumn
ciiCircSmallHellos = _CiiCircSmallHellos_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 12),
    _CiiCircSmallHellos_Type()
)
ciiCircSmallHellos.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiCircSmallHellos.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircSmallHellos.setDescription("Can we send unpadded hellos on LAN circuits? 'false' means LAN Hellos must be padded. Implementations should allow the administrator to read this value. An implementation need not be able to support unpadded hellos to be conformant.")
_CiiCircLastUpTime_Type = TimeTicks
_CiiCircLastUpTime_Object = MibTableColumn
ciiCircLastUpTime = _CiiCircLastUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 13),
    _CiiCircLastUpTime_Type()
)
ciiCircLastUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiCircLastUpTime.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLastUpTime.setDescription("If the circuit is enabled, the value of sysUpTime when ciiCircAdminState most recently entered the state 'on'. If the circuit is not 'on', the value of sysUpTime when the circuit last entered state 'on', 0 if the circuit has never been 'on'.")


class _CiiCirc3WayEnabled_Type(TruthValue):
    """Custom type ciiCirc3WayEnabled based on TruthValue"""
    defaultValue = 1


_CiiCirc3WayEnabled_Type.__name__ = "TruthValue"
_CiiCirc3WayEnabled_Object = MibTableColumn
ciiCirc3WayEnabled = _CiiCirc3WayEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 14),
    _CiiCirc3WayEnabled_Type()
)
ciiCirc3WayEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiCirc3WayEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ciiCirc3WayEnabled.setDescription("Is this circuit enabled to run 3Way handshake?")
_CiiCircExtendedCircID_Type = Unsigned32
_CiiCircExtendedCircID_Object = MibTableColumn
ciiCircExtendedCircID = _CiiCircExtendedCircID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 3, 2, 1, 15),
    _CiiCircExtendedCircID_Type()
)
ciiCircExtendedCircID.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiCircExtendedCircID.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircExtendedCircID.setDescription("The value to be used as the extended circuit ID in 3Way handshake. This value is only used if ciiCirc3WayEnabled is true, and must be unique across all circuits on this IS.")
_CiiCircLevelValues_ObjectIdentity = ObjectIdentity
ciiCircLevelValues = _CiiCircLevelValues_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4)
)
_CiiCircLevelTable_Object = MibTable
ciiCircLevelTable = _CiiCircLevelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ciiCircLevelTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelTable.setDescription("Level specific information about circuits used by IS-IS")
_CiiCircLevelEntry_Object = MibTableRow
ciiCircLevelEntry = _CiiCircLevelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1)
)
ciiCircLevelEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiCircIndex"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiCircLevelIndex"),
)
if mibBuilder.loadTexts:
    ciiCircLevelEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelEntry.setDescription("An ciiCircLevelEntry exists for each level on each circuit used by Integrated IS-IS on this system.")


class _CiiCircLevelIndex_Type(Integer32):
    """Custom type ciiCircLevelIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("level1IS", 1),
          ("level2IS", 2))
    )


_CiiCircLevelIndex_Type.__name__ = "Integer32"
_CiiCircLevelIndex_Object = MibTableColumn
ciiCircLevelIndex = _CiiCircLevelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1, 1),
    _CiiCircLevelIndex_Type()
)
ciiCircLevelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiCircLevelIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelIndex.setDescription("The level that this entry describes.")


class _CiiCircLevelMetric_Type(CiiDefaultMetric):
    """Custom type ciiCircLevelMetric based on CiiDefaultMetric"""
    defaultValue = 10


_CiiCircLevelMetric_Type.__name__ = "CiiDefaultMetric"
_CiiCircLevelMetric_Object = MibTableColumn
ciiCircLevelMetric = _CiiCircLevelMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1, 2),
    _CiiCircLevelMetric_Type()
)
ciiCircLevelMetric.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiCircLevelMetric.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelMetric.setReference("{ISIS.aoi l1DefaultMetric (35)}")
if mibBuilder.loadTexts:
    ciiCircLevelMetric.setDescription("The metric value of this circuit for this level.")


class _CiiCircLevelWideMetric_Type(CiiWideMetric):
    """Custom type ciiCircLevelWideMetric based on CiiWideMetric"""
    defaultValue = 10


_CiiCircLevelWideMetric_Type.__name__ = "CiiWideMetric"
_CiiCircLevelWideMetric_Object = MibTableColumn
ciiCircLevelWideMetric = _CiiCircLevelWideMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1, 3),
    _CiiCircLevelWideMetric_Type()
)
ciiCircLevelWideMetric.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiCircLevelWideMetric.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelWideMetric.setDescription("The wide metric value of this circuit for this level.")


class _CiiCircLevelISPriority_Type(CiiISPriority):
    """Custom type ciiCircLevelISPriority based on CiiISPriority"""
    defaultValue = 64


_CiiCircLevelISPriority_Type.__name__ = "CiiISPriority"
_CiiCircLevelISPriority_Object = MibTableColumn
ciiCircLevelISPriority = _CiiCircLevelISPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1, 4),
    _CiiCircLevelISPriority_Type()
)
ciiCircLevelISPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiCircLevelISPriority.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelISPriority.setReference("{ISIS.aoi l2IntermediateSystemPriority (73)}")
if mibBuilder.loadTexts:
    ciiCircLevelISPriority.setDescription("The priority for becoming LAN Designated Intermediate System at this level.")


class _CiiCircLevelIDOctet_Type(Integer32):
    """Custom type ciiCircLevelIDOctet based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiiCircLevelIDOctet_Type.__name__ = "Integer32"
_CiiCircLevelIDOctet_Object = MibTableColumn
ciiCircLevelIDOctet = _CiiCircLevelIDOctet_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1, 5),
    _CiiCircLevelIDOctet_Type()
)
ciiCircLevelIDOctet.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiCircLevelIDOctet.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelIDOctet.setDescription("A one byte identifier that can be used in protocol packets to identify a circuit. Values of ciiCircLevelIDOctet do not need to be unique. They are only required to differ on LANs where the Intermediate System is the Designated Intermediate System.")
_CiiCircLevelID_Type = CiiCircuitID
_CiiCircLevelID_Object = MibTableColumn
ciiCircLevelID = _CiiCircLevelID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1, 6),
    _CiiCircLevelID_Type()
)
ciiCircLevelID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiCircLevelID.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelID.setReference("{ISIS.aoi ptPtCircuitID (51)}")
if mibBuilder.loadTexts:
    ciiCircLevelID.setDescription("On a point to point circuit with a fully initialized adjacency to a peer IS, the value of this object is the circuit ID negotiated during adjacency initialization. On a point to point circuit without such an adjacency, the value is the concatenation of the local system ID and the one byte ciiCircLevelIDOctet for this circuit i.e. the value that would be proposed for the circuit ID. On other circuit types, the value returned is the zero length OCTET STRING.")
_CiiCircLevelDesIS_Type = CiiCircuitID
_CiiCircLevelDesIS_Object = MibTableColumn
ciiCircLevelDesIS = _CiiCircLevelDesIS_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1, 7),
    _CiiCircLevelDesIS_Type()
)
ciiCircLevelDesIS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiCircLevelDesIS.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelDesIS.setReference("{ISIS.aoi l2DesignatedIntermediateSystem (75)}")
if mibBuilder.loadTexts:
    ciiCircLevelDesIS.setDescription("The ID of the LAN Designated Intermediate System on this circuit at this level. If, for any reason, this system is not partaking in the relevant Designated Intermediate System election process, then the value returned is the zero length OCTET STRING.")


class _CiiCircLevelHelloMultiplier_Type(Integer32):
    """Custom type ciiCircLevelHelloMultiplier based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 100),
    )


_CiiCircLevelHelloMultiplier_Type.__name__ = "Integer32"
_CiiCircLevelHelloMultiplier_Object = MibTableColumn
ciiCircLevelHelloMultiplier = _CiiCircLevelHelloMultiplier_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1, 8),
    _CiiCircLevelHelloMultiplier_Type()
)
ciiCircLevelHelloMultiplier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiCircLevelHelloMultiplier.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelHelloMultiplier.setReference("{ISIS.aoi iSISHelloTimer (45)}")
if mibBuilder.loadTexts:
    ciiCircLevelHelloMultiplier.setDescription("This value is multiplied by the corresponding HelloTimer and the result in seconds (rounded up) is used as the holding time in transmitted hellos, to be used by receivers of hello packets from this IS")


class _CiiCircLevelHelloTimer_Type(Integer32):
    """Custom type ciiCircLevelHelloTimer based on Integer32"""
    defaultValue = 3000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 600000),
    )


_CiiCircLevelHelloTimer_Type.__name__ = "Integer32"
_CiiCircLevelHelloTimer_Object = MibTableColumn
ciiCircLevelHelloTimer = _CiiCircLevelHelloTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1, 9),
    _CiiCircLevelHelloTimer_Type()
)
ciiCircLevelHelloTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiCircLevelHelloTimer.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelHelloTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ciiCircLevelHelloTimer.setReference("{ISIS.aoi iSISHelloTimer (45)}")
if mibBuilder.loadTexts:
    ciiCircLevelHelloTimer.setDescription("Maximum period, in milliseconds, between IIH PDUs on multiaccess networks at this level for LANs. The value at L1 is used as the period between Hellos on L1L2 point to point circuits. Setting this value at level 2 on an L1L2 point to point circuit will result in an error of InconsistentValue. This object follows the resettingTimer behavior.")


class _CiiCircLevelDRHelloTimer_Type(Integer32):
    """Custom type ciiCircLevelDRHelloTimer based on Integer32"""
    defaultValue = 1000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 120000),
    )


_CiiCircLevelDRHelloTimer_Type.__name__ = "Integer32"
_CiiCircLevelDRHelloTimer_Object = MibTableColumn
ciiCircLevelDRHelloTimer = _CiiCircLevelDRHelloTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1, 10),
    _CiiCircLevelDRHelloTimer_Type()
)
ciiCircLevelDRHelloTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiCircLevelDRHelloTimer.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelDRHelloTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ciiCircLevelDRHelloTimer.setReference("{ISIS.aoi iSISHelloTimer (45)}")
if mibBuilder.loadTexts:
    ciiCircLevelDRHelloTimer.setDescription("Period, in milliseconds, between Hello PDUs on multiaccess networks when this IS is the Designated Intermediate System. This object follows the resettingTimer behavior.")


class _CiiCircLevelLSPThrottle_Type(CiiUnsigned16TC):
    """Custom type ciiCircLevelLSPThrottle based on CiiUnsigned16TC"""
    defaultValue = 30

    subtypeSpec = CiiUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiiCircLevelLSPThrottle_Type.__name__ = "CiiUnsigned16TC"
_CiiCircLevelLSPThrottle_Object = MibTableColumn
ciiCircLevelLSPThrottle = _CiiCircLevelLSPThrottle_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1, 11),
    _CiiCircLevelLSPThrottle_Type()
)
ciiCircLevelLSPThrottle.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiCircLevelLSPThrottle.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelLSPThrottle.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ciiCircLevelLSPThrottle.setReference("{ISIS.aoi minimumBroadcastLSPTransmissionInterval (5)}")
if mibBuilder.loadTexts:
    ciiCircLevelLSPThrottle.setDescription("Minimal interval of time, in milliseconds, between transmissions of LSPs on an interface at this level.")


class _CiiCircLevelMinLSPRetransInt_Type(Integer32):
    """Custom type ciiCircLevelMinLSPRetransInt based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 300),
    )


_CiiCircLevelMinLSPRetransInt_Type.__name__ = "Integer32"
_CiiCircLevelMinLSPRetransInt_Object = MibTableColumn
ciiCircLevelMinLSPRetransInt = _CiiCircLevelMinLSPRetransInt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1, 12),
    _CiiCircLevelMinLSPRetransInt_Type()
)
ciiCircLevelMinLSPRetransInt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiCircLevelMinLSPRetransInt.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelMinLSPRetransInt.setUnits("seconds")
if mibBuilder.loadTexts:
    ciiCircLevelMinLSPRetransInt.setReference("{ISIS.aoi minimumLSPTransmissionInterval (5)}")
if mibBuilder.loadTexts:
    ciiCircLevelMinLSPRetransInt.setDescription("Minimum interval, in seconds, between re-transmission of an LSP at this level. This object follows the resettingTimer behavior. Note that ciiCircLevelLSPThrottle controls how fast we send back to back LSPs. This variable controls how fast we re-send the same LSP.")


class _CiiCircLevelCSNPInterval_Type(Integer32):
    """Custom type ciiCircLevelCSNPInterval based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_CiiCircLevelCSNPInterval_Type.__name__ = "Integer32"
_CiiCircLevelCSNPInterval_Object = MibTableColumn
ciiCircLevelCSNPInterval = _CiiCircLevelCSNPInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1, 13),
    _CiiCircLevelCSNPInterval_Type()
)
ciiCircLevelCSNPInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiCircLevelCSNPInterval.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelCSNPInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ciiCircLevelCSNPInterval.setReference("{ISIS.aoi completeSNPInterval (8)}")
if mibBuilder.loadTexts:
    ciiCircLevelCSNPInterval.setDescription("Interval of time, in seconds, between periodic transmission of a complete set of CSNPs on multiaccess networks if this router is the designated router at this level. This object follows the resettingTimer behavior.")


class _CiiCircLevelPartSNPInterval_Type(Integer32):
    """Custom type ciiCircLevelPartSNPInterval based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 120),
    )


_CiiCircLevelPartSNPInterval_Type.__name__ = "Integer32"
_CiiCircLevelPartSNPInterval_Object = MibTableColumn
ciiCircLevelPartSNPInterval = _CiiCircLevelPartSNPInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 4, 1, 1, 14),
    _CiiCircLevelPartSNPInterval_Type()
)
ciiCircLevelPartSNPInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciiCircLevelPartSNPInterval.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLevelPartSNPInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ciiCircLevelPartSNPInterval.setReference("{ISIS.aoi partialSNPInterval (14)}")
if mibBuilder.loadTexts:
    ciiCircLevelPartSNPInterval.setDescription("Minimum interval in seconds between sending Partial Sequence Number PDUs at this level. This object follows the resettingTimer behavior.")
_CiiCounters_ObjectIdentity = ObjectIdentity
ciiCounters = _CiiCounters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5)
)
_CiiSystemCounterTable_Object = MibTable
ciiSystemCounterTable = _CiiSystemCounterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1)
)
if mibBuilder.loadTexts:
    ciiSystemCounterTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiSystemCounterTable.setDescription("System wide counters for this Intermediate System.")
_CiiSystemCounterEntry_Object = MibTableRow
ciiSystemCounterEntry = _CiiSystemCounterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1, 1)
)
ciiSystemCounterEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiSysStatLevel"),
)
if mibBuilder.loadTexts:
    ciiSystemCounterEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiSystemCounterEntry.setDescription("System-wide IS-IS counters.")


class _CiiSysStatLevel_Type(Integer32):
    """Custom type ciiSysStatLevel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("level1IS", 1),
          ("level2IS", 2))
    )


_CiiSysStatLevel_Type.__name__ = "Integer32"
_CiiSysStatLevel_Object = MibTableColumn
ciiSysStatLevel = _CiiSysStatLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1, 1, 1),
    _CiiSysStatLevel_Type()
)
ciiSysStatLevel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiSysStatLevel.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysStatLevel.setDescription("The level that this entry describes.")
_CiiSysStatCorrLSPs_Type = Counter32
_CiiSysStatCorrLSPs_Object = MibTableColumn
ciiSysStatCorrLSPs = _CiiSysStatCorrLSPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1, 1, 2),
    _CiiSysStatCorrLSPs_Type()
)
ciiSysStatCorrLSPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiSysStatCorrLSPs.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysStatCorrLSPs.setUnits("frames")
if mibBuilder.loadTexts:
    ciiSysStatCorrLSPs.setReference("{ISIS.aoi corruptedLSPsDetected (19)}")
if mibBuilder.loadTexts:
    ciiSysStatCorrLSPs.setDescription("Number of corrupted in-memory LSP frames detected. LSPs received from the wire with a bad checksum are silently dropped and not counted. LSPs received from the wire with parse errors are counted by ciiSysStatLSPErrors.")
_CiiSysStatAuthTypeFails_Type = Counter32
_CiiSysStatAuthTypeFails_Object = MibTableColumn
ciiSysStatAuthTypeFails = _CiiSysStatAuthTypeFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1, 1, 3),
    _CiiSysStatAuthTypeFails_Type()
)
ciiSysStatAuthTypeFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiSysStatAuthTypeFails.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysStatAuthTypeFails.setUnits("frames")
if mibBuilder.loadTexts:
    ciiSysStatAuthTypeFails.setDescription("The number of frames with authentication type mismatches recognized by this Intermediate System.")
_CiiSysStatAuthFails_Type = Counter32
_CiiSysStatAuthFails_Object = MibTableColumn
ciiSysStatAuthFails = _CiiSysStatAuthFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1, 1, 4),
    _CiiSysStatAuthFails_Type()
)
ciiSysStatAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiSysStatAuthFails.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysStatAuthFails.setUnits("frames")
if mibBuilder.loadTexts:
    ciiSysStatAuthFails.setDescription("The number of frames with authentication failures recognized by this Intermediate System.")
_CiiSysStatLSPDbaseOloads_Type = Counter32
_CiiSysStatLSPDbaseOloads_Object = MibTableColumn
ciiSysStatLSPDbaseOloads = _CiiSysStatLSPDbaseOloads_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1, 1, 5),
    _CiiSysStatLSPDbaseOloads_Type()
)
ciiSysStatLSPDbaseOloads.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiSysStatLSPDbaseOloads.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysStatLSPDbaseOloads.setReference("{ISIS.aoi lSPL1DatabaseOverloads (20)}")
if mibBuilder.loadTexts:
    ciiSysStatLSPDbaseOloads.setDescription("Number of times the LSP database has become overloaded.")
_CiiSysStatManAddrDropFromAreas_Type = Counter32
_CiiSysStatManAddrDropFromAreas_Object = MibTableColumn
ciiSysStatManAddrDropFromAreas = _CiiSysStatManAddrDropFromAreas_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1, 1, 6),
    _CiiSysStatManAddrDropFromAreas_Type()
)
ciiSysStatManAddrDropFromAreas.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiSysStatManAddrDropFromAreas.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysStatManAddrDropFromAreas.setReference("{ISIS.aoi manualAddressesDroppedFromArea (21)}")
if mibBuilder.loadTexts:
    ciiSysStatManAddrDropFromAreas.setDescription("Number of times a manual address has been dropped from the area.")
_CiiSysStatAttmptToExMaxSeqNums_Type = Counter32
_CiiSysStatAttmptToExMaxSeqNums_Object = MibTableColumn
ciiSysStatAttmptToExMaxSeqNums = _CiiSysStatAttmptToExMaxSeqNums_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1, 1, 7),
    _CiiSysStatAttmptToExMaxSeqNums_Type()
)
ciiSysStatAttmptToExMaxSeqNums.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiSysStatAttmptToExMaxSeqNums.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysStatAttmptToExMaxSeqNums.setReference("{ISIS.aoi attemptsToExceedmaximumSequenceNumber (22)}")
if mibBuilder.loadTexts:
    ciiSysStatAttmptToExMaxSeqNums.setDescription("Number of times the IS has attempted to exceed the maximum sequence number.")
_CiiSysStatSeqNumSkips_Type = Counter32
_CiiSysStatSeqNumSkips_Object = MibTableColumn
ciiSysStatSeqNumSkips = _CiiSysStatSeqNumSkips_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1, 1, 8),
    _CiiSysStatSeqNumSkips_Type()
)
ciiSysStatSeqNumSkips.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiSysStatSeqNumSkips.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysStatSeqNumSkips.setReference("{ISIS.aoi sequenceNumberSkips (23)}")
if mibBuilder.loadTexts:
    ciiSysStatSeqNumSkips.setDescription("Number of times a sequence number skip has occurred.")
_CiiSysStatOwnLSPPurges_Type = Counter32
_CiiSysStatOwnLSPPurges_Object = MibTableColumn
ciiSysStatOwnLSPPurges = _CiiSysStatOwnLSPPurges_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1, 1, 9),
    _CiiSysStatOwnLSPPurges_Type()
)
ciiSysStatOwnLSPPurges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiSysStatOwnLSPPurges.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysStatOwnLSPPurges.setReference("{ISIS.aoi ownLSPPurges (24)}")
if mibBuilder.loadTexts:
    ciiSysStatOwnLSPPurges.setDescription("Number of times a zero-aged copy of the system's own LSP is received from some other node.")
_CiiSysStatIDFieldLenMismatches_Type = Counter32
_CiiSysStatIDFieldLenMismatches_Object = MibTableColumn
ciiSysStatIDFieldLenMismatches = _CiiSysStatIDFieldLenMismatches_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1, 1, 10),
    _CiiSysStatIDFieldLenMismatches_Type()
)
ciiSysStatIDFieldLenMismatches.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiSysStatIDFieldLenMismatches.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysStatIDFieldLenMismatches.setUnits("frames")
if mibBuilder.loadTexts:
    ciiSysStatIDFieldLenMismatches.setReference("{ISIS.aoi iDFieldLengthMismatches (25)}")
if mibBuilder.loadTexts:
    ciiSysStatIDFieldLenMismatches.setDescription("Number of times a PDU is received with a different value for ID field length to that of the receiving system.")
_CiiSysStatPartChanges_Type = Counter32
_CiiSysStatPartChanges_Object = MibTableColumn
ciiSysStatPartChanges = _CiiSysStatPartChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1, 1, 11),
    _CiiSysStatPartChanges_Type()
)
ciiSysStatPartChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiSysStatPartChanges.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysStatPartChanges.setDescription("Partition changes")
_CiiSysStatSPFRuns_Type = Counter32
_CiiSysStatSPFRuns_Object = MibTableColumn
ciiSysStatSPFRuns = _CiiSysStatSPFRuns_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1, 1, 12),
    _CiiSysStatSPFRuns_Type()
)
ciiSysStatSPFRuns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiSysStatSPFRuns.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysStatSPFRuns.setDescription("Number of times we ran SPF at this level.")
_CiiSysStatLSPErrors_Type = Counter32
_CiiSysStatLSPErrors_Object = MibTableColumn
ciiSysStatLSPErrors = _CiiSysStatLSPErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 1, 1, 13),
    _CiiSysStatLSPErrors_Type()
)
ciiSysStatLSPErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiSysStatLSPErrors.setStatus("current")
if mibBuilder.loadTexts:
    ciiSysStatLSPErrors.setUnits("frames")
if mibBuilder.loadTexts:
    ciiSysStatLSPErrors.setDescription("Number of LSP frames with errors we have received.")
_CiiCircuitCounterTable_Object = MibTable
ciiCircuitCounterTable = _CiiCircuitCounterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 2)
)
if mibBuilder.loadTexts:
    ciiCircuitCounterTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircuitCounterTable.setDescription("Circuit specific counters for this Intermediate System.")
_CiiCircuitCounterEntry_Object = MibTableRow
ciiCircuitCounterEntry = _CiiCircuitCounterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 2, 1)
)
ciiCircuitCounterEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiCircIndex"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiCircuitType"),
)
if mibBuilder.loadTexts:
    ciiCircuitCounterEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircuitCounterEntry.setDescription("An ciiCircuitCounterEntry exists for each circuit used by Integrated IS-IS on this system.")


class _CiiCircuitType_Type(Integer32):
    """Custom type ciiCircuitType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("lanlevel1", 1),
          ("lanlevel2", 2),
          ("p2pcircuit", 3))
    )


_CiiCircuitType_Type.__name__ = "Integer32"
_CiiCircuitType_Object = MibTableColumn
ciiCircuitType = _CiiCircuitType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 2, 1, 1),
    _CiiCircuitType_Type()
)
ciiCircuitType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiCircuitType.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircuitType.setDescription("What type of circuit saw these counts? The point to point Hello PDU includes both L1 and L2, and ISs form a single adjacency on point to point links. Thus we combine counts on point to point links into one group.")
_CiiCircAdjChanges_Type = Counter32
_CiiCircAdjChanges_Object = MibTableColumn
ciiCircAdjChanges = _CiiCircAdjChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 2, 1, 2),
    _CiiCircAdjChanges_Type()
)
ciiCircAdjChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiCircAdjChanges.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircAdjChanges.setReference("{ISIS.aoi changesInAdjacencyState (40)}")
if mibBuilder.loadTexts:
    ciiCircAdjChanges.setDescription("The number of times an adjacency state change has occurred on this circuit.")
_CiiCircNumAdj_Type = Unsigned32
_CiiCircNumAdj_Object = MibTableColumn
ciiCircNumAdj = _CiiCircNumAdj_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 2, 1, 3),
    _CiiCircNumAdj_Type()
)
ciiCircNumAdj.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiCircNumAdj.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircNumAdj.setReference("{ISIS.aoi changesInAdjacencyState (40)}")
if mibBuilder.loadTexts:
    ciiCircNumAdj.setDescription("The number of adjacencies on this circuit.")
_CiiCircInitFails_Type = Counter32
_CiiCircInitFails_Object = MibTableColumn
ciiCircInitFails = _CiiCircInitFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 2, 1, 4),
    _CiiCircInitFails_Type()
)
ciiCircInitFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiCircInitFails.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircInitFails.setDescription("The number of times initialization of this circuit has failed. This counts events such as PPP NCP failures. Failures to form an adjacency are counted by ciiCircRejAdjs.")
_CiiCircRejAdjs_Type = Counter32
_CiiCircRejAdjs_Object = MibTableColumn
ciiCircRejAdjs = _CiiCircRejAdjs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 2, 1, 5),
    _CiiCircRejAdjs_Type()
)
ciiCircRejAdjs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiCircRejAdjs.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircRejAdjs.setReference("{ISIS.aoi rejectedAdjacencies (42)}")
if mibBuilder.loadTexts:
    ciiCircRejAdjs.setDescription("The number of times an adjacency has been rejected on this circuit.")
_CiiCircIDFieldLenMismatches_Type = Counter32
_CiiCircIDFieldLenMismatches_Object = MibTableColumn
ciiCircIDFieldLenMismatches = _CiiCircIDFieldLenMismatches_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 2, 1, 6),
    _CiiCircIDFieldLenMismatches_Type()
)
ciiCircIDFieldLenMismatches.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiCircIDFieldLenMismatches.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircIDFieldLenMismatches.setUnits("frames")
if mibBuilder.loadTexts:
    ciiCircIDFieldLenMismatches.setReference("{ISIS.aoi iDFieldLengthMismatches (25)}")
if mibBuilder.loadTexts:
    ciiCircIDFieldLenMismatches.setDescription("The number of times an IS-IS control PDU with an ID field length different to that for this system has been received.")
_CiiCircMaxAreaAddrMismatches_Type = Counter32
_CiiCircMaxAreaAddrMismatches_Object = MibTableColumn
ciiCircMaxAreaAddrMismatches = _CiiCircMaxAreaAddrMismatches_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 2, 1, 7),
    _CiiCircMaxAreaAddrMismatches_Type()
)
ciiCircMaxAreaAddrMismatches.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiCircMaxAreaAddrMismatches.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircMaxAreaAddrMismatches.setReference("{ISIS.aoi iDFieldLengthMismatches (25)}")
if mibBuilder.loadTexts:
    ciiCircMaxAreaAddrMismatches.setDescription("The number of times an IS-IS control PDU with a max area address field different to that for this system has been received.")
_CiiCircAuthTypeFails_Type = Counter32
_CiiCircAuthTypeFails_Object = MibTableColumn
ciiCircAuthTypeFails = _CiiCircAuthTypeFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 2, 1, 8),
    _CiiCircAuthTypeFails_Type()
)
ciiCircAuthTypeFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiCircAuthTypeFails.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircAuthTypeFails.setDescription("The number of times an IS-IS control PDU with an auth type field different to that for this system has been received.")
_CiiCircAuthFails_Type = Counter32
_CiiCircAuthFails_Object = MibTableColumn
ciiCircAuthFails = _CiiCircAuthFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 2, 1, 9),
    _CiiCircAuthFails_Type()
)
ciiCircAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiCircAuthFails.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircAuthFails.setDescription("The number of times an IS-IS control PDU with the correct auth type has failed to pass authentication validation.")
_CiiCircLANDesISChanges_Type = Counter32
_CiiCircLANDesISChanges_Object = MibTableColumn
ciiCircLANDesISChanges = _CiiCircLANDesISChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 2, 1, 10),
    _CiiCircLANDesISChanges_Type()
)
ciiCircLANDesISChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiCircLANDesISChanges.setStatus("current")
if mibBuilder.loadTexts:
    ciiCircLANDesISChanges.setDescription("The number of times the Designated IS has changed on this circuit at this level. If the circuit is point to point, this count is zero.")
_CiiPacketCounterTable_Object = MibTable
ciiPacketCounterTable = _CiiPacketCounterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 3)
)
if mibBuilder.loadTexts:
    ciiPacketCounterTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiPacketCounterTable.setDescription("Information about IS-IS protocol traffic at one level on one circuit in one direction")
_CiiPacketCounterEntry_Object = MibTableRow
ciiPacketCounterEntry = _CiiPacketCounterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 3, 1)
)
ciiPacketCounterEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiCircIndex"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiPacketCountLevel"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiPacketCountDirection"),
)
if mibBuilder.loadTexts:
    ciiPacketCounterEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiPacketCounterEntry.setDescription("Information about IS-IS protocol traffic at one level on one circuit in one direction")


class _CiiPacketCountLevel_Type(Integer32):
    """Custom type ciiPacketCountLevel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("level1", 1),
          ("level2", 2))
    )


_CiiPacketCountLevel_Type.__name__ = "Integer32"
_CiiPacketCountLevel_Object = MibTableColumn
ciiPacketCountLevel = _CiiPacketCountLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 3, 1, 1),
    _CiiPacketCountLevel_Type()
)
ciiPacketCountLevel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiPacketCountLevel.setStatus("current")
if mibBuilder.loadTexts:
    ciiPacketCountLevel.setDescription("The level at which these PDU counts have been collected.")


class _CiiPacketCountDirection_Type(Integer32):
    """Custom type ciiPacketCountDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("sending", 1),
          ("receiving", 2))
    )


_CiiPacketCountDirection_Type.__name__ = "Integer32"
_CiiPacketCountDirection_Object = MibTableColumn
ciiPacketCountDirection = _CiiPacketCountDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 3, 1, 2),
    _CiiPacketCountDirection_Type()
)
ciiPacketCountDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiPacketCountDirection.setStatus("current")
if mibBuilder.loadTexts:
    ciiPacketCountDirection.setDescription("Were we sending or receiving these PDUs?")
_CiiPacketCountIIHellos_Type = Counter32
_CiiPacketCountIIHellos_Object = MibTableColumn
ciiPacketCountIIHellos = _CiiPacketCountIIHellos_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 3, 1, 3),
    _CiiPacketCountIIHellos_Type()
)
ciiPacketCountIIHellos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiPacketCountIIHellos.setStatus("current")
if mibBuilder.loadTexts:
    ciiPacketCountIIHellos.setUnits("frames")
if mibBuilder.loadTexts:
    ciiPacketCountIIHellos.setReference("{ISIS.aoi iSISControlPDUsSent (43)}")
if mibBuilder.loadTexts:
    ciiPacketCountIIHellos.setDescription("The number of IS-IS Hello PDU frames seen in this direction at this level. Point-to-Point IIH PDUs are counted at the lowest enabled level: at L1 on L1 or L1L2 circuits, and at L2 otherwise.")
_CiiPacketCountISHellos_Type = Counter32
_CiiPacketCountISHellos_Object = MibTableColumn
ciiPacketCountISHellos = _CiiPacketCountISHellos_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 3, 1, 4),
    _CiiPacketCountISHellos_Type()
)
ciiPacketCountISHellos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiPacketCountISHellos.setStatus("current")
if mibBuilder.loadTexts:
    ciiPacketCountISHellos.setUnits("frames")
if mibBuilder.loadTexts:
    ciiPacketCountISHellos.setDescription("The number of ES-IS Hello PDU frames seen in this direction. ISH PDUs are counted at the lowest enabled level: at L1 on L1 or L1L2 circuits, and at L2 otherwise.")
_CiiPacketCountESHellos_Type = Counter32
_CiiPacketCountESHellos_Object = MibTableColumn
ciiPacketCountESHellos = _CiiPacketCountESHellos_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 3, 1, 5),
    _CiiPacketCountESHellos_Type()
)
ciiPacketCountESHellos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiPacketCountESHellos.setStatus("current")
if mibBuilder.loadTexts:
    ciiPacketCountESHellos.setUnits("frames")
if mibBuilder.loadTexts:
    ciiPacketCountESHellos.setDescription("The number of ES Hello PDU frames seen in this direction. ESH PDUs are counted at the lowest enabled level: at L1 on L1 or L1L2 circuits, and at L2 otherwise.")
_CiiPacketCountLSPs_Type = Counter32
_CiiPacketCountLSPs_Object = MibTableColumn
ciiPacketCountLSPs = _CiiPacketCountLSPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 3, 1, 6),
    _CiiPacketCountLSPs_Type()
)
ciiPacketCountLSPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiPacketCountLSPs.setStatus("current")
if mibBuilder.loadTexts:
    ciiPacketCountLSPs.setUnits("frames")
if mibBuilder.loadTexts:
    ciiPacketCountLSPs.setReference("{ISIS.aoi iSISControlPDUsSent (43)}")
if mibBuilder.loadTexts:
    ciiPacketCountLSPs.setDescription("The number of IS-IS LSP frames seen in this direction at this level.")
_CiiPacketCountCSNPs_Type = Counter32
_CiiPacketCountCSNPs_Object = MibTableColumn
ciiPacketCountCSNPs = _CiiPacketCountCSNPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 3, 1, 7),
    _CiiPacketCountCSNPs_Type()
)
ciiPacketCountCSNPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiPacketCountCSNPs.setStatus("current")
if mibBuilder.loadTexts:
    ciiPacketCountCSNPs.setUnits("frames")
if mibBuilder.loadTexts:
    ciiPacketCountCSNPs.setReference("{ISIS.aoi iSISControlPDUsSent (43)}")
if mibBuilder.loadTexts:
    ciiPacketCountCSNPs.setDescription("The number of IS-IS CSNP frames seen in this direction at this level.")
_CiiPacketCountPSNPs_Type = Counter32
_CiiPacketCountPSNPs_Object = MibTableColumn
ciiPacketCountPSNPs = _CiiPacketCountPSNPs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 3, 1, 8),
    _CiiPacketCountPSNPs_Type()
)
ciiPacketCountPSNPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiPacketCountPSNPs.setStatus("current")
if mibBuilder.loadTexts:
    ciiPacketCountPSNPs.setUnits("frames")
if mibBuilder.loadTexts:
    ciiPacketCountPSNPs.setReference("{ISIS.aoi iSISControlPDUsSent (43)}")
if mibBuilder.loadTexts:
    ciiPacketCountPSNPs.setDescription("The number of IS-IS PSNP frames seen in this direction at this level.")
_CiiPacketCountUnknowns_Type = Counter32
_CiiPacketCountUnknowns_Object = MibTableColumn
ciiPacketCountUnknowns = _CiiPacketCountUnknowns_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 5, 3, 1, 9),
    _CiiPacketCountUnknowns_Type()
)
ciiPacketCountUnknowns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiPacketCountUnknowns.setStatus("current")
if mibBuilder.loadTexts:
    ciiPacketCountUnknowns.setUnits("frames")
if mibBuilder.loadTexts:
    ciiPacketCountUnknowns.setReference("{ISIS.aoi iSISControlPDUsSent (43)}")
if mibBuilder.loadTexts:
    ciiPacketCountUnknowns.setDescription("The number of unknown IS-IS PDU frames seen at this level.")
_CiiISAdj_ObjectIdentity = ObjectIdentity
ciiISAdj = _CiiISAdj_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6)
)
_CiiISAdjTable_Object = MibTable
ciiISAdjTable = _CiiISAdjTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 1)
)
if mibBuilder.loadTexts:
    ciiISAdjTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjTable.setDescription("The table of adjacencies to Intermediate Systems.")
_CiiISAdjEntry_Object = MibTableRow
ciiISAdjEntry = _CiiISAdjEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 1, 1)
)
ciiISAdjEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiCircIndex"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiISAdjIndex"),
)
if mibBuilder.loadTexts:
    ciiISAdjEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjEntry.setDescription("Each entry corresponds to one adjacency to an Intermediate System on this system.")


class _CiiISAdjIndex_Type(Integer32):
    """Custom type ciiISAdjIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2000000000),
    )


_CiiISAdjIndex_Type.__name__ = "Integer32"
_CiiISAdjIndex_Object = MibTableColumn
ciiISAdjIndex = _CiiISAdjIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 1, 1, 1),
    _CiiISAdjIndex_Type()
)
ciiISAdjIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiISAdjIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjIndex.setDescription("A unique value identifying the IS adjacency from all other such adjacencies on this circuit. This value is automatically assigned by the system when the adjacency is created.")


class _CiiISAdjState_Type(Integer32):
    """Custom type ciiISAdjState based on Integer32"""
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
        *(("down", 1),
          ("initializing", 2),
          ("up", 3),
          ("failed", 4))
    )


_CiiISAdjState_Type.__name__ = "Integer32"
_CiiISAdjState_Object = MibTableColumn
ciiISAdjState = _CiiISAdjState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 1, 1, 2),
    _CiiISAdjState_Type()
)
ciiISAdjState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiISAdjState.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjState.setReference("{ISIS.aoi adjacencyState (78)}")
if mibBuilder.loadTexts:
    ciiISAdjState.setDescription("The state of the adjacency")


class _CiiISAdj3WayState_Type(Integer32):
    """Custom type ciiISAdj3WayState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 0),
          ("initializing", 1),
          ("down", 2),
          ("failed", 3))
    )


_CiiISAdj3WayState_Type.__name__ = "Integer32"
_CiiISAdj3WayState_Object = MibTableColumn
ciiISAdj3WayState = _CiiISAdj3WayState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 1, 1, 3),
    _CiiISAdj3WayState_Type()
)
ciiISAdj3WayState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiISAdj3WayState.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdj3WayState.setReference("{ RFC 3373 }")
if mibBuilder.loadTexts:
    ciiISAdj3WayState.setDescription("The 3Way state of the adjacency. These are picked to match the historical on-the-wire representation of the 3Way state, and are not intended to match ciiISAdjState.")
_CiiISAdjNeighSNPAAddress_Type = CiiOSINSAddress
_CiiISAdjNeighSNPAAddress_Object = MibTableColumn
ciiISAdjNeighSNPAAddress = _CiiISAdjNeighSNPAAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 1, 1, 4),
    _CiiISAdjNeighSNPAAddress_Type()
)
ciiISAdjNeighSNPAAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiISAdjNeighSNPAAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjNeighSNPAAddress.setReference("{ISIS.aoi neighbourSNPAAddress (79)}")
if mibBuilder.loadTexts:
    ciiISAdjNeighSNPAAddress.setDescription("The SNPA address of the neighboring system.")


class _CiiISAdjNeighSysType_Type(Integer32):
    """Custom type ciiISAdjNeighSysType based on Integer32"""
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
        *(("l1IntermediateSystem", 1),
          ("l2IntermediateSystem", 2),
          ("l1L2IntermediateSystem", 3),
          ("unknown", 4))
    )


_CiiISAdjNeighSysType_Type.__name__ = "Integer32"
_CiiISAdjNeighSysType_Object = MibTableColumn
ciiISAdjNeighSysType = _CiiISAdjNeighSysType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 1, 1, 5),
    _CiiISAdjNeighSysType_Type()
)
ciiISAdjNeighSysType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiISAdjNeighSysType.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjNeighSysType.setReference("{ISIS.aoi neighbourSystemType (80)}")
if mibBuilder.loadTexts:
    ciiISAdjNeighSysType.setDescription("The type of the neighboring system.")
_CiiISAdjNeighSysID_Type = CiiSystemID
_CiiISAdjNeighSysID_Object = MibTableColumn
ciiISAdjNeighSysID = _CiiISAdjNeighSysID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 1, 1, 6),
    _CiiISAdjNeighSysID_Type()
)
ciiISAdjNeighSysID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiISAdjNeighSysID.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjNeighSysID.setReference("{ISIS.aoi neighbourSystemIds (83)}")
if mibBuilder.loadTexts:
    ciiISAdjNeighSysID.setDescription("The system ID of the neighboring Intermediate System.")
_CiiISAdjNbrExtendedCircID_Type = Unsigned32
_CiiISAdjNbrExtendedCircID_Object = MibTableColumn
ciiISAdjNbrExtendedCircID = _CiiISAdjNbrExtendedCircID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 1, 1, 7),
    _CiiISAdjNbrExtendedCircID_Type()
)
ciiISAdjNbrExtendedCircID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiISAdjNbrExtendedCircID.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjNbrExtendedCircID.setDescription("The 4 byte Extended Circuit ID learned from the Neighbor during 3-way handshake, or 0.")


class _CiiISAdjUsage_Type(Integer32):
    """Custom type ciiISAdjUsage based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("level1", 1),
          ("level2", 2),
          ("level1and2", 3))
    )


_CiiISAdjUsage_Type.__name__ = "Integer32"
_CiiISAdjUsage_Object = MibTableColumn
ciiISAdjUsage = _CiiISAdjUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 1, 1, 8),
    _CiiISAdjUsage_Type()
)
ciiISAdjUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiISAdjUsage.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjUsage.setReference("{ISIS.aoi adjacencyUsage (82)}")
if mibBuilder.loadTexts:
    ciiISAdjUsage.setDescription("How is the adjacency used? On a point-to-point link, this might be level1and2, but on a LAN, the usage will be level1 on the adjacency between peers at L1, and level2 for the adjacency between peers at L2.")


class _CiiISAdjHoldTimer_Type(CiiUnsigned16TC):
    """Custom type ciiISAdjHoldTimer based on CiiUnsigned16TC"""
    subtypeSpec = CiiUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiiISAdjHoldTimer_Type.__name__ = "CiiUnsigned16TC"
_CiiISAdjHoldTimer_Object = MibTableColumn
ciiISAdjHoldTimer = _CiiISAdjHoldTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 1, 1, 9),
    _CiiISAdjHoldTimer_Type()
)
ciiISAdjHoldTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiISAdjHoldTimer.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjHoldTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    ciiISAdjHoldTimer.setReference("{ISIS.aoi holdingTimer (85)}")
if mibBuilder.loadTexts:
    ciiISAdjHoldTimer.setDescription("The holding time in seconds for this adjacency. This value is based on received IIH PDUs and the elapsed time since receipt.")
_CiiISAdjNeighPriority_Type = CiiISPriority
_CiiISAdjNeighPriority_Object = MibTableColumn
ciiISAdjNeighPriority = _CiiISAdjNeighPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 1, 1, 10),
    _CiiISAdjNeighPriority_Type()
)
ciiISAdjNeighPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiISAdjNeighPriority.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjNeighPriority.setReference("{ISIS.aoi lANPriority (86)}")
if mibBuilder.loadTexts:
    ciiISAdjNeighPriority.setDescription("Priority of the neighboring Intermediate System for becoming the Designated Intermediate System.")
_CiiISAdjLastUpTime_Type = TimeTicks
_CiiISAdjLastUpTime_Object = MibTableColumn
ciiISAdjLastUpTime = _CiiISAdjLastUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 1, 1, 11),
    _CiiISAdjLastUpTime_Type()
)
ciiISAdjLastUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiISAdjLastUpTime.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjLastUpTime.setUnits("hundredths of a second")
if mibBuilder.loadTexts:
    ciiISAdjLastUpTime.setDescription("If the ciiISAdjState is in state 'up', the value of sysUpTime when the adjacency most recently entered the state 'up', or 0 if it has never been in state 'up'.")
_CiiISAdjAreaAddrTable_Object = MibTable
ciiISAdjAreaAddrTable = _CiiISAdjAreaAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 2)
)
if mibBuilder.loadTexts:
    ciiISAdjAreaAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjAreaAddrTable.setReference("{ISIS.aoi areaAddressesOfNeighbour (84)}")
if mibBuilder.loadTexts:
    ciiISAdjAreaAddrTable.setDescription("This table contains the set of Area Addresses of neighboring Intermediate Systems as reported in received IIH PDUs.")
_CiiISAdjAreaAddrEntry_Object = MibTableRow
ciiISAdjAreaAddrEntry = _CiiISAdjAreaAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 2, 1)
)
ciiISAdjAreaAddrEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiCircIndex"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiISAdjIndex"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiISAdjAreaAddrIndex"),
)
if mibBuilder.loadTexts:
    ciiISAdjAreaAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjAreaAddrEntry.setDescription("Each entry contains one Area Address reported by a neighboring Intermediate System in its IIH PDUs.")


class _CiiISAdjAreaAddrIndex_Type(Integer32):
    """Custom type ciiISAdjAreaAddrIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2000000000),
    )


_CiiISAdjAreaAddrIndex_Type.__name__ = "Integer32"
_CiiISAdjAreaAddrIndex_Object = MibTableColumn
ciiISAdjAreaAddrIndex = _CiiISAdjAreaAddrIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 2, 1, 1),
    _CiiISAdjAreaAddrIndex_Type()
)
ciiISAdjAreaAddrIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiISAdjAreaAddrIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjAreaAddrIndex.setDescription("An index for the areas associated with one neighbor. This provides a simple way to walk the table.")
_CiiISAdjAreaAddress_Type = CiiOSINSAddress
_CiiISAdjAreaAddress_Object = MibTableColumn
ciiISAdjAreaAddress = _CiiISAdjAreaAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 2, 1, 2),
    _CiiISAdjAreaAddress_Type()
)
ciiISAdjAreaAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiISAdjAreaAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjAreaAddress.setDescription("One Area Address as reported in IIH PDUs received from the neighbor.")
_CiiISAdjIPAddrTable_Object = MibTable
ciiISAdjIPAddrTable = _CiiISAdjIPAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 3)
)
if mibBuilder.loadTexts:
    ciiISAdjIPAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjIPAddrTable.setDescription("This table contains the set of IP Addresses of neighboring Intermediate Systems as reported in received IIH PDUs.")
_CiiISAdjIPAddrEntry_Object = MibTableRow
ciiISAdjIPAddrEntry = _CiiISAdjIPAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 3, 1)
)
ciiISAdjIPAddrEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiCircIndex"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiISAdjIndex"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiISAdjIPAddrIndex"),
)
if mibBuilder.loadTexts:
    ciiISAdjIPAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjIPAddrEntry.setDescription("Each entry contains one IP Address reported by a neighboring Intermediate System in its IIH PDUs.")


class _CiiISAdjIPAddrIndex_Type(Integer32):
    """Custom type ciiISAdjIPAddrIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2000000000),
    )


_CiiISAdjIPAddrIndex_Type.__name__ = "Integer32"
_CiiISAdjIPAddrIndex_Object = MibTableColumn
ciiISAdjIPAddrIndex = _CiiISAdjIPAddrIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 3, 1, 1),
    _CiiISAdjIPAddrIndex_Type()
)
ciiISAdjIPAddrIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiISAdjIPAddrIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjIPAddrIndex.setDescription("An index to this table which identifies the IP addresses to which this entry belongs.")
_CiiISAdjIPAddrType_Type = InetAddressType
_CiiISAdjIPAddrType_Object = MibTableColumn
ciiISAdjIPAddrType = _CiiISAdjIPAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 3, 1, 2),
    _CiiISAdjIPAddrType_Type()
)
ciiISAdjIPAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiISAdjIPAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjIPAddrType.setDescription("The type of one IP Address as reported in IIH PDUs received from the neighbor.")


class _CiiISAdjIPAddrAddress_Type(InetAddress):
    """Custom type ciiISAdjIPAddrAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )


_CiiISAdjIPAddrAddress_Type.__name__ = "InetAddress"
_CiiISAdjIPAddrAddress_Object = MibTableColumn
ciiISAdjIPAddrAddress = _CiiISAdjIPAddrAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 3, 1, 3),
    _CiiISAdjIPAddrAddress_Type()
)
ciiISAdjIPAddrAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiISAdjIPAddrAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjIPAddrAddress.setDescription("One IP Address as reported in IIH PDUs received from the neighbor.")
_CiiISAdjProtSuppTable_Object = MibTable
ciiISAdjProtSuppTable = _CiiISAdjProtSuppTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 4)
)
if mibBuilder.loadTexts:
    ciiISAdjProtSuppTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjProtSuppTable.setDescription("This table contains the set of protocols supported by neighboring Intermediate Systems as reported in received IIH PDUs.")
_CiiISAdjProtSuppEntry_Object = MibTableRow
ciiISAdjProtSuppEntry = _CiiISAdjProtSuppEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 4, 1)
)
ciiISAdjProtSuppEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiCircIndex"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiISAdjIndex"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiISAdjProtSuppProtocol"),
)
if mibBuilder.loadTexts:
    ciiISAdjProtSuppEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjProtSuppEntry.setDescription("Each entry contains one protocol supported by a neighboring Intermediate System as reported in its IIH PDUs.")
_CiiISAdjProtSuppProtocol_Type = CiiSupportedProtocol
_CiiISAdjProtSuppProtocol_Object = MibTableColumn
ciiISAdjProtSuppProtocol = _CiiISAdjProtSuppProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 6, 4, 1, 1),
    _CiiISAdjProtSuppProtocol_Type()
)
ciiISAdjProtSuppProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiISAdjProtSuppProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ciiISAdjProtSuppProtocol.setDescription("One supported protocol as reported in IIH PDUs received from the neighbor.")
_CiiReachAddr_ObjectIdentity = ObjectIdentity
ciiReachAddr = _CiiReachAddr_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 7)
)
_CiiRATable_Object = MibTable
ciiRATable = _CiiRATable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 7, 1)
)
if mibBuilder.loadTexts:
    ciiRATable.setStatus("current")
if mibBuilder.loadTexts:
    ciiRATable.setDescription("The table of Reachable Addresses to NSAPs or Address Prefixes.")
_CiiRAEntry_Object = MibTableRow
ciiRAEntry = _CiiRAEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 7, 1, 1)
)
ciiRAEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiCircIndex"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiRAIndex"),
)
if mibBuilder.loadTexts:
    ciiRAEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiRAEntry.setDescription("Each entry defines a Reachable Address to a NSAP or Address Prefix.")


class _CiiRAIndex_Type(Integer32):
    """Custom type ciiRAIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2000000000),
    )


_CiiRAIndex_Type.__name__ = "Integer32"
_CiiRAIndex_Object = MibTableColumn
ciiRAIndex = _CiiRAIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 7, 1, 1, 1),
    _CiiRAIndex_Type()
)
ciiRAIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiRAIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciiRAIndex.setDescription("The identifier for this ciiRAEntry. This value must be unique amongst all Reachable Addresses on the same parent Circuit. This object follows the index and ManualOrAutomatic behaviors.")
_CiiRAExistState_Type = RowStatus
_CiiRAExistState_Object = MibTableColumn
ciiRAExistState = _CiiRAExistState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 7, 1, 1, 2),
    _CiiRAExistState_Type()
)
ciiRAExistState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiRAExistState.setStatus("current")
if mibBuilder.loadTexts:
    ciiRAExistState.setDescription("The existence state of this Reachable Address. This object follows the ManualOrAutomatic behaviors.")


class _CiiRAAdminState_Type(CiiAdminState):
    """Custom type ciiRAAdminState based on CiiAdminState"""
    defaultValue = 2


_CiiRAAdminState_Type.__name__ = "CiiAdminState"
_CiiRAAdminState_Object = MibTableColumn
ciiRAAdminState = _CiiRAAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 7, 1, 1, 3),
    _CiiRAAdminState_Type()
)
ciiRAAdminState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiRAAdminState.setStatus("current")
if mibBuilder.loadTexts:
    ciiRAAdminState.setDescription("The administrative state of the Reachable Address. This object follows the CiiAdminState and ManualOrAutomatic behaviors.")
_CiiRAAddrPrefix_Type = CiiOSINSAddress
_CiiRAAddrPrefix_Object = MibTableColumn
ciiRAAddrPrefix = _CiiRAAddrPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 7, 1, 1, 4),
    _CiiRAAddrPrefix_Type()
)
ciiRAAddrPrefix.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiRAAddrPrefix.setStatus("current")
if mibBuilder.loadTexts:
    ciiRAAddrPrefix.setReference("{ISIS.aoi addressPrefix (98)}")
if mibBuilder.loadTexts:
    ciiRAAddrPrefix.setDescription("The destination of this Reachable Address. This is an Address Prefix. This object follows the replaceOnlyWhileDisabled and ManualOrAutomatic behaviors.")


class _CiiRAMapType_Type(Integer32):
    """Custom type ciiRAMapType based on Integer32"""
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
          ("explicit", 2),
          ("extractIDI", 3),
          ("extractDSP", 4))
    )


_CiiRAMapType_Type.__name__ = "Integer32"
_CiiRAMapType_Object = MibTableColumn
ciiRAMapType = _CiiRAMapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 7, 1, 1, 5),
    _CiiRAMapType_Type()
)
ciiRAMapType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiRAMapType.setStatus("current")
if mibBuilder.loadTexts:
    ciiRAMapType.setReference("{ISO10589-ISIS.aoi mappingType (107)}")
if mibBuilder.loadTexts:
    ciiRAMapType.setDescription("The type of mapping to be employed to ascertain the SNPA Address which should be used in forwarding PDUs for this Reachable Address prefix. This object follows the ManualOrAutomatic behavior. The following values of mapping type are defined: none: The mapping is null because the neighbor SNPA is implicit by nature of the subnetwork (e.g. a point-to-point linkage). explicit: The subnetwork addresses in the object ciiRASNPAAddress is to be used. extractIDI: The SNPA is embedded in the IDI of the destination NSAP Address. The mapping algorithm extracts the SNPA to be used according to the format and encoding rules of ISO8473/Add2. This SNPA extraction algorithm can be used in conjunction with Reachable Address prefixes from the X.121, F.69, E.163 and E.164 addressing subdomains. extractDSP: All, or a suffix, of the SNPA is embedded in the DSP of the destination address. This SNPA extraction algorithm extracts the embedded subnetwork addressing information by performing a logical AND of the ciiRASNPAMask object value with the destination address. The part of the SNPA extracted from the destination NSAP is appended to the ciiRASNPAPrefix object value to form the next hop subnetwork addressing information.")


class _CiiRAMetric_Type(CiiDefaultMetric):
    """Custom type ciiRAMetric based on CiiDefaultMetric"""
    defaultValue = 20


_CiiRAMetric_Type.__name__ = "CiiDefaultMetric"
_CiiRAMetric_Object = MibTableColumn
ciiRAMetric = _CiiRAMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 7, 1, 1, 6),
    _CiiRAMetric_Type()
)
ciiRAMetric.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiRAMetric.setStatus("current")
if mibBuilder.loadTexts:
    ciiRAMetric.setReference("{ISIS.aoi DefaultMetric (99)}")
if mibBuilder.loadTexts:
    ciiRAMetric.setDescription("The metric value for reaching the specified prefix over this circuit. This object follows the ManualOrAutomatic behavior.")


class _CiiRAMetricType_Type(CiiMetricType):
    """Custom type ciiRAMetricType based on CiiMetricType"""
    defaultValue = 1


_CiiRAMetricType_Type.__name__ = "CiiMetricType"
_CiiRAMetricType_Object = MibTableColumn
ciiRAMetricType = _CiiRAMetricType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 7, 1, 1, 7),
    _CiiRAMetricType_Type()
)
ciiRAMetricType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiRAMetricType.setStatus("current")
if mibBuilder.loadTexts:
    ciiRAMetricType.setReference("{ISIS.aoi DefaultMetricType (103)}")
if mibBuilder.loadTexts:
    ciiRAMetricType.setDescription("Indicates whether the metric is internal or external. This object follows the ManualOrAutomatic behavior.")


class _CiiRASNPAAddress_Type(CiiOSINSAddress):
    """Custom type ciiRASNPAAddress based on CiiOSINSAddress"""
    defaultHexValue = ""


_CiiRASNPAAddress_Type.__name__ = "CiiOSINSAddress"
_CiiRASNPAAddress_Object = MibTableColumn
ciiRASNPAAddress = _CiiRASNPAAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 7, 1, 1, 8),
    _CiiRASNPAAddress_Type()
)
ciiRASNPAAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiRASNPAAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciiRASNPAAddress.setReference("{ISIS.aoi sNPAAddresses (109)}")
if mibBuilder.loadTexts:
    ciiRASNPAAddress.setDescription("The SNPA Address to which a PDU may be forwarded in order to reach a destination which matches the address prefix of the Reachable Address. This object follows the ManualOrAutomatic behavior.")


class _CiiRASNPAMask_Type(CiiOSINSAddress):
    """Custom type ciiRASNPAMask based on CiiOSINSAddress"""
    defaultHexValue = "00"


_CiiRASNPAMask_Type.__name__ = "CiiOSINSAddress"
_CiiRASNPAMask_Object = MibTableColumn
ciiRASNPAMask = _CiiRASNPAMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 7, 1, 1, 9),
    _CiiRASNPAMask_Type()
)
ciiRASNPAMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiRASNPAMask.setStatus("current")
if mibBuilder.loadTexts:
    ciiRASNPAMask.setReference("{ISIS.aoi sNPAMask (122)}")
if mibBuilder.loadTexts:
    ciiRASNPAMask.setDescription("A bit mask with 1 bits indicating the positions in the effective destination address from which embedded SNPA information is to be extracted. For the extraction the first octet of the ciiRASNPAMask object value is aligned with the first octet (AFI) of the NSAP Address. If the ciiRASNPAMask object value and NSAP Address are of different lengths, the shorter of the two is logically padded with zeros before performing the extraction. This object follows the ManualOrAutomatic behavior.")


class _CiiRASNPAPrefix_Type(CiiOSINSAddress):
    """Custom type ciiRASNPAPrefix based on CiiOSINSAddress"""
    defaultHexValue = "00"


_CiiRASNPAPrefix_Type.__name__ = "CiiOSINSAddress"
_CiiRASNPAPrefix_Object = MibTableColumn
ciiRASNPAPrefix = _CiiRASNPAPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 7, 1, 1, 10),
    _CiiRASNPAPrefix_Type()
)
ciiRASNPAPrefix.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiRASNPAPrefix.setStatus("current")
if mibBuilder.loadTexts:
    ciiRASNPAPrefix.setReference("{ISIS.aoi sNPAPrefix (123)}")
if mibBuilder.loadTexts:
    ciiRASNPAPrefix.setDescription("A fixed SNPA prefix for use when the ciiRAMapType is extractDSP. The SNPA Address to use is formed by concatenating the fixed SNPA prefix with a variable SNPA part that is extracted from the effective destination address. For Reachable Address prefixes in which the entire SNPA is embedded in the DSP the SNPA Prefix shall be null. This object follows the ManualOrAutomatic behavior.")


class _CiiRAType_Type(Integer32):
    """Custom type ciiRAType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("manual", 1),
          ("automatic", 2))
    )


_CiiRAType_Type.__name__ = "Integer32"
_CiiRAType_Object = MibTableColumn
ciiRAType = _CiiRAType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 7, 1, 1, 11),
    _CiiRAType_Type()
)
ciiRAType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiRAType.setStatus("current")
if mibBuilder.loadTexts:
    ciiRAType.setDescription("The type of Reachable address. Those of type manual are created by the network manager. Those of type automatic are created through propagation of routing information from another routing protocol (eg. IDRP). ")
_CiiIPReachAddr_ObjectIdentity = ObjectIdentity
ciiIPReachAddr = _CiiIPReachAddr_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8)
)
_CiiIPRATable_Object = MibTable
ciiIPRATable = _CiiIPRATable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1)
)
if mibBuilder.loadTexts:
    ciiIPRATable.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRATable.setDescription("The table of IP Reachable Addresses to networks, subnetworks or hosts either manually configured or learned from another protocol.")
_CiiIPRAEntry_Object = MibTableRow
ciiIPRAEntry = _CiiIPRAEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1)
)
ciiIPRAEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiIPRADestType"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiIPRADest"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiIPRADestPrefixLen"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiIPRANextHopIndex"),
)
if mibBuilder.loadTexts:
    ciiIPRAEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRAEntry.setDescription("Each entry defines an IP Reachable Address to a network, subnetwork or host. Each IP Reachable Address may have multiple entries in the table, one for each equal cost path to the reachable address.")
_CiiIPRADestType_Type = InetAddressType
_CiiIPRADestType_Object = MibTableColumn
ciiIPRADestType = _CiiIPRADestType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1, 1),
    _CiiIPRADestType_Type()
)
ciiIPRADestType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiIPRADestType.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRADestType.setDescription("The type of this IP Reachable Address. This object follows the ManualOrAutomatic behavior.")


class _CiiIPRADest_Type(InetAddress):
    """Custom type ciiIPRADest based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )


_CiiIPRADest_Type.__name__ = "InetAddress"
_CiiIPRADest_Object = MibTableColumn
ciiIPRADest = _CiiIPRADest_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1, 2),
    _CiiIPRADest_Type()
)
ciiIPRADest.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiIPRADest.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRADest.setDescription("The destination of this IP Reachable Address. This is either a network address, subnetwork address or host address. This object follows the ManualOrAutomatic behavior.")


class _CiiIPRADestPrefixLen_Type(InetAddressPrefixLength):
    """Custom type ciiIPRADestPrefixLen based on InetAddressPrefixLength"""
    subtypeSpec = InetAddressPrefixLength.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_CiiIPRADestPrefixLen_Type.__name__ = "InetAddressPrefixLength"
_CiiIPRADestPrefixLen_Object = MibTableColumn
ciiIPRADestPrefixLen = _CiiIPRADestPrefixLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1, 3),
    _CiiIPRADestPrefixLen_Type()
)
ciiIPRADestPrefixLen.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiIPRADestPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRADestPrefixLen.setDescription("The length of the IP Netmask for Reachability Address. This object follows the ManualOrAutomatic behavior.")


class _CiiIPRANextHopIndex_Type(Integer32):
    """Custom type ciiIPRANextHopIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiiIPRANextHopIndex_Type.__name__ = "Integer32"
_CiiIPRANextHopIndex_Object = MibTableColumn
ciiIPRANextHopIndex = _CiiIPRANextHopIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1, 4),
    _CiiIPRANextHopIndex_Type()
)
ciiIPRANextHopIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiIPRANextHopIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRANextHopIndex.setDescription("Index of next hop. Used when there are multiple Equal Cost Multipath alternatives for the same destination.")
_CiiIPRANextHopType_Type = InetAddressType
_CiiIPRANextHopType_Object = MibTableColumn
ciiIPRANextHopType = _CiiIPRANextHopType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1, 5),
    _CiiIPRANextHopType_Type()
)
ciiIPRANextHopType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPRANextHopType.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRANextHopType.setDescription("The type of the IP next hop address.")


class _CiiIPRANextHop_Type(InetAddress):
    """Custom type ciiIPRANextHop based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )


_CiiIPRANextHop_Type.__name__ = "InetAddress"
_CiiIPRANextHop_Object = MibTableColumn
ciiIPRANextHop = _CiiIPRANextHop_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1, 6),
    _CiiIPRANextHop_Type()
)
ciiIPRANextHop.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPRANextHop.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRANextHop.setDescription("The IP next hop to this destination.")


class _CiiIPRAType_Type(Integer32):
    """Custom type ciiIPRAType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("manual", 1),
          ("automatic", 2))
    )


_CiiIPRAType_Type.__name__ = "Integer32"
_CiiIPRAType_Object = MibTableColumn
ciiIPRAType = _CiiIPRAType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1, 7),
    _CiiIPRAType_Type()
)
ciiIPRAType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPRAType.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRAType.setDescription("The type of this IP Reachable Address. Those of type manual are created by the network manager. Those of type automatic are created through propagation of routing information from another routing protocol. This object follows the ManualOrAutomatic behavior.")
_CiiIPRAExistState_Type = RowStatus
_CiiIPRAExistState_Object = MibTableColumn
ciiIPRAExistState = _CiiIPRAExistState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1, 8),
    _CiiIPRAExistState_Type()
)
ciiIPRAExistState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPRAExistState.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRAExistState.setDescription("The state of this IP Reachable Address. This object follows the ExistenceState and ManualOrAutomatic behaviors.")


class _CiiIPRAAdminState_Type(CiiAdminState):
    """Custom type ciiIPRAAdminState based on CiiAdminState"""
    defaultValue = 2


_CiiIPRAAdminState_Type.__name__ = "CiiAdminState"
_CiiIPRAAdminState_Object = MibTableColumn
ciiIPRAAdminState = _CiiIPRAAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1, 9),
    _CiiIPRAAdminState_Type()
)
ciiIPRAAdminState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPRAAdminState.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRAAdminState.setDescription("The administrative state of the IP Reachable Address. This object follows the CiiAdminState and ManualOrAutomatic behaviors.")


class _CiiIPRAMetric_Type(CiiDefaultMetric):
    """Custom type ciiIPRAMetric based on CiiDefaultMetric"""
    defaultValue = 10


_CiiIPRAMetric_Type.__name__ = "CiiDefaultMetric"
_CiiIPRAMetric_Object = MibTableColumn
ciiIPRAMetric = _CiiIPRAMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1, 10),
    _CiiIPRAMetric_Type()
)
ciiIPRAMetric.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPRAMetric.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRAMetric.setDescription("The metric value for reaching the specified destination over this circuit. This object follows the ManualOrAutomatic behavior.")


class _CiiIPRAMetricType_Type(CiiMetricType):
    """Custom type ciiIPRAMetricType based on CiiMetricType"""
    defaultValue = 1


_CiiIPRAMetricType_Type.__name__ = "CiiMetricType"
_CiiIPRAMetricType_Object = MibTableColumn
ciiIPRAMetricType = _CiiIPRAMetricType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1, 11),
    _CiiIPRAMetricType_Type()
)
ciiIPRAMetricType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPRAMetricType.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRAMetricType.setDescription("Indicates whether the metric is internal or external. This object follows the ManualOrAutomatic behavior.")


class _CiiIPRAFullMetric_Type(CiiFullMetric):
    """Custom type ciiIPRAFullMetric based on CiiFullMetric"""
    defaultValue = 10


_CiiIPRAFullMetric_Type.__name__ = "CiiFullMetric"
_CiiIPRAFullMetric_Object = MibTableColumn
ciiIPRAFullMetric = _CiiIPRAFullMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1, 12),
    _CiiIPRAFullMetric_Type()
)
ciiIPRAFullMetric.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPRAFullMetric.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRAFullMetric.setDescription("The wide metric value for reaching the specified destination over this circuit. This object follows the ManualOrAutomatic behavior.")


class _CiiIPRASNPAAddress_Type(CiiOSINSAddress):
    """Custom type ciiIPRASNPAAddress based on CiiOSINSAddress"""
    defaultHexValue = ""


_CiiIPRASNPAAddress_Type.__name__ = "CiiOSINSAddress"
_CiiIPRASNPAAddress_Object = MibTableColumn
ciiIPRASNPAAddress = _CiiIPRASNPAAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1, 13),
    _CiiIPRASNPAAddress_Type()
)
ciiIPRASNPAAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciiIPRASNPAAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRASNPAAddress.setDescription("The SNPA Address to which a PDU may be forwarded in order to reach a destination which matches this IP Reachable Address. This object follows the ManualOrAutomatic behavior.")


class _CiiIPRASourceType_Type(Integer32):
    """Custom type ciiIPRASourceType based on Integer32"""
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("static", 1),
          ("direct", 2),
          ("ospfv2", 3),
          ("ospfv3", 4),
          ("isis", 5),
          ("rip", 6),
          ("igrp", 7),
          ("eigrp", 8),
          ("bgp", 9),
          ("other", 10))
    )


_CiiIPRASourceType_Type.__name__ = "Integer32"
_CiiIPRASourceType_Object = MibTableColumn
ciiIPRASourceType = _CiiIPRASourceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 8, 1, 1, 14),
    _CiiIPRASourceType_Type()
)
ciiIPRASourceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiIPRASourceType.setStatus("current")
if mibBuilder.loadTexts:
    ciiIPRASourceType.setDescription("The origin of this route.")
_CiiLSPDataBase_ObjectIdentity = ObjectIdentity
ciiLSPDataBase = _CiiLSPDataBase_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9)
)
_CiiLSPSummaryTable_Object = MibTable
ciiLSPSummaryTable = _CiiLSPSummaryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 1)
)
if mibBuilder.loadTexts:
    ciiLSPSummaryTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPSummaryTable.setDescription("The table of LSP Headers.")
_CiiLSPSummaryEntry_Object = MibTableRow
ciiLSPSummaryEntry = _CiiLSPSummaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 1, 1)
)
ciiLSPSummaryEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiLSPLevel"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiLSPID"),
)
if mibBuilder.loadTexts:
    ciiLSPSummaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPSummaryEntry.setDescription("Each entry provides a summary describing an LSP currently stored in the system.")
_CiiLSPLevel_Type = CiiISLevel
_CiiLSPLevel_Object = MibTableColumn
ciiLSPLevel = _CiiLSPLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 1, 1, 1),
    _CiiLSPLevel_Type()
)
ciiLSPLevel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiLSPLevel.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPLevel.setDescription("At which level does this LSP appear?")
_CiiLSPID_Type = CiiLinkStatePDUID
_CiiLSPID_Object = MibTableColumn
ciiLSPID = _CiiLSPID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 1, 1, 2),
    _CiiLSPID_Type()
)
ciiLSPID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiLSPID.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPID.setDescription("The 8 byte LSP ID, consisting of the SystemID, Circuit ID, and Fragment Number.")
_CiiLSPSeq_Type = Unsigned32
_CiiLSPSeq_Object = MibTableColumn
ciiLSPSeq = _CiiLSPSeq_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 1, 1, 3),
    _CiiLSPSeq_Type()
)
ciiLSPSeq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiLSPSeq.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPSeq.setDescription("The sequence number for this LSP.")
_CiiLSPZeroLife_Type = TruthValue
_CiiLSPZeroLife_Object = MibTableColumn
ciiLSPZeroLife = _CiiLSPZeroLife_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 1, 1, 4),
    _CiiLSPZeroLife_Type()
)
ciiLSPZeroLife.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiLSPZeroLife.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPZeroLife.setDescription("Is this LSP being purged by this System?")
_CiiLSPChecksum_Type = CiiUnsigned16TC
_CiiLSPChecksum_Object = MibTableColumn
ciiLSPChecksum = _CiiLSPChecksum_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 1, 1, 5),
    _CiiLSPChecksum_Type()
)
ciiLSPChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiLSPChecksum.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPChecksum.setDescription("The 16 bit Fletcher Checksum.")
_CiiLSPLifetimeRemain_Type = CiiUnsigned16TC
_CiiLSPLifetimeRemain_Object = MibTableColumn
ciiLSPLifetimeRemain = _CiiLSPLifetimeRemain_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 1, 1, 6),
    _CiiLSPLifetimeRemain_Type()
)
ciiLSPLifetimeRemain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiLSPLifetimeRemain.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPLifetimeRemain.setUnits("seconds")
if mibBuilder.loadTexts:
    ciiLSPLifetimeRemain.setDescription("The remaining lifetime in seconds for this LSP.")
_CiiLSPPDULength_Type = CiiUnsigned16TC
_CiiLSPPDULength_Object = MibTableColumn
ciiLSPPDULength = _CiiLSPPDULength_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 1, 1, 7),
    _CiiLSPPDULength_Type()
)
ciiLSPPDULength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiLSPPDULength.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPPDULength.setDescription("The length of this LSP.")
_CiiLSPAttributes_Type = CiiUnsigned8TC
_CiiLSPAttributes_Object = MibTableColumn
ciiLSPAttributes = _CiiLSPAttributes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 1, 1, 8),
    _CiiLSPAttributes_Type()
)
ciiLSPAttributes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiLSPAttributes.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPAttributes.setDescription("Flags carried by the LSP.")
_CiiLSPTLVTable_Object = MibTable
ciiLSPTLVTable = _CiiLSPTLVTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 2)
)
if mibBuilder.loadTexts:
    ciiLSPTLVTable.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPTLVTable.setDescription("The contents of each LSP.")
_CiiLSPTLVEntry_Object = MibTableRow
ciiLSPTLVEntry = _CiiLSPTLVEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 2, 1)
)
ciiLSPTLVEntry.setIndexNames(
    (0, "CISCO-IETF-ISIS-MIB", "ciiLSPLevel"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiLSPID"),
    (0, "CISCO-IETF-ISIS-MIB", "ciiLSPTLVIndex"),
)
if mibBuilder.loadTexts:
    ciiLSPTLVEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPTLVEntry.setDescription("Each entry describes an LSP current stored in the system.")
_CiiLSPTLVIndex_Type = Unsigned32
_CiiLSPTLVIndex_Object = MibTableColumn
ciiLSPTLVIndex = _CiiLSPTLVIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 2, 1, 1),
    _CiiLSPTLVIndex_Type()
)
ciiLSPTLVIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciiLSPTLVIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPTLVIndex.setDescription("The index of this TLV in the LSP. The first TLV has index 1 and the Nth TLV has an index of N.")
_CiiLSPTLVSeq_Type = Unsigned32
_CiiLSPTLVSeq_Object = MibTableColumn
ciiLSPTLVSeq = _CiiLSPTLVSeq_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 2, 1, 2),
    _CiiLSPTLVSeq_Type()
)
ciiLSPTLVSeq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiLSPTLVSeq.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPTLVSeq.setDescription("The sequence number for this LSP.")
_CiiLSPTLVChecksum_Type = CiiUnsigned16TC
_CiiLSPTLVChecksum_Object = MibTableColumn
ciiLSPTLVChecksum = _CiiLSPTLVChecksum_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 2, 1, 3),
    _CiiLSPTLVChecksum_Type()
)
ciiLSPTLVChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiLSPTLVChecksum.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPTLVChecksum.setDescription("The 16 bit Fletcher Checksum.")
_CiiLSPTLVType_Type = CiiUnsigned8TC
_CiiLSPTLVType_Object = MibTableColumn
ciiLSPTLVType = _CiiLSPTLVType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 2, 1, 4),
    _CiiLSPTLVType_Type()
)
ciiLSPTLVType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiLSPTLVType.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPTLVType.setDescription("The type of this TLV.")
_CiiLSPTLVLen_Type = CiiUnsigned8TC
_CiiLSPTLVLen_Object = MibTableColumn
ciiLSPTLVLen = _CiiLSPTLVLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 2, 1, 5),
    _CiiLSPTLVLen_Type()
)
ciiLSPTLVLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiLSPTLVLen.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPTLVLen.setDescription("The length of this TLV.")


class _CiiLSPTLVValue_Type(OctetString):
    """Custom type ciiLSPTLVValue based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CiiLSPTLVValue_Type.__name__ = "OctetString"
_CiiLSPTLVValue_Object = MibTableColumn
ciiLSPTLVValue = _CiiLSPTLVValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 9, 2, 1, 6),
    _CiiLSPTLVValue_Type()
)
ciiLSPTLVValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciiLSPTLVValue.setStatus("current")
if mibBuilder.loadTexts:
    ciiLSPTLVValue.setDescription("The value of this TLV.")
_CiiNotification_ObjectIdentity = ObjectIdentity
ciiNotification = _CiiNotification_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10)
)
_CiiNotificationEntry_ObjectIdentity = ObjectIdentity
ciiNotificationEntry = _CiiNotificationEntry_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10, 1)
)
_CiiPduLspId_Type = CiiLinkStatePDUID
_CiiPduLspId_Object = MibScalar
ciiPduLspId = _CiiPduLspId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10, 1, 1),
    _CiiPduLspId_Type()
)
ciiPduLspId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciiPduLspId.setStatus("current")
if mibBuilder.loadTexts:
    ciiPduLspId.setDescription("An Octet String that uniquely identifies a Link State PDU.")
_CiiPduFragment_Type = CiiPDUHeader
_CiiPduFragment_Object = MibScalar
ciiPduFragment = _CiiPduFragment_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10, 1, 2),
    _CiiPduFragment_Type()
)
ciiPduFragment.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciiPduFragment.setStatus("current")
if mibBuilder.loadTexts:
    ciiPduFragment.setDescription("Holds up to 64 initial bytes of a PDU that triggered the notification.")
_CiiPduFieldLen_Type = CiiUnsigned8TC
_CiiPduFieldLen_Object = MibScalar
ciiPduFieldLen = _CiiPduFieldLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10, 1, 3),
    _CiiPduFieldLen_Type()
)
ciiPduFieldLen.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciiPduFieldLen.setStatus("current")
if mibBuilder.loadTexts:
    ciiPduFieldLen.setDescription("Holds the System ID length reported in PDU we received.")
_CiiPduMaxAreaAddress_Type = CiiUnsigned8TC
_CiiPduMaxAreaAddress_Object = MibScalar
ciiPduMaxAreaAddress = _CiiPduMaxAreaAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10, 1, 4),
    _CiiPduMaxAreaAddress_Type()
)
ciiPduMaxAreaAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciiPduMaxAreaAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciiPduMaxAreaAddress.setDescription("Holds the Max Area Addresses reported in a PDU we received.")
_CiiPduProtocolVersion_Type = CiiUnsigned8TC
_CiiPduProtocolVersion_Object = MibScalar
ciiPduProtocolVersion = _CiiPduProtocolVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10, 1, 5),
    _CiiPduProtocolVersion_Type()
)
ciiPduProtocolVersion.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciiPduProtocolVersion.setStatus("current")
if mibBuilder.loadTexts:
    ciiPduProtocolVersion.setDescription("Holds the Protocol version reported in PDU we received.")


class _CiiPduLspSize_Type(Integer32):
    """Custom type ciiPduLspSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiiPduLspSize_Type.__name__ = "Integer32"
_CiiPduLspSize_Object = MibScalar
ciiPduLspSize = _CiiPduLspSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10, 1, 6),
    _CiiPduLspSize_Type()
)
ciiPduLspSize.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciiPduLspSize.setStatus("current")
if mibBuilder.loadTexts:
    ciiPduLspSize.setDescription("Holds the size of LSP we received that is too big to forward.")


class _CiiPduOriginatingBufferSize_Type(CiiUnsigned16TC):
    """Custom type ciiPduOriginatingBufferSize based on CiiUnsigned16TC"""
    subtypeSpec = CiiUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16000),
    )


_CiiPduOriginatingBufferSize_Type.__name__ = "CiiUnsigned16TC"
_CiiPduOriginatingBufferSize_Object = MibScalar
ciiPduOriginatingBufferSize = _CiiPduOriginatingBufferSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10, 1, 7),
    _CiiPduOriginatingBufferSize_Type()
)
ciiPduOriginatingBufferSize.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciiPduOriginatingBufferSize.setStatus("current")
if mibBuilder.loadTexts:
    ciiPduOriginatingBufferSize.setDescription("Holds the size of ciiSysLevelOrigLSPBuffSize advertised by the peer in the originatingLSPBufferSize TLV.")


class _CiiPduProtocolsSupported_Type(OctetString):
    """Custom type ciiPduProtocolsSupported based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CiiPduProtocolsSupported_Type.__name__ = "OctetString"
_CiiPduProtocolsSupported_Object = MibScalar
ciiPduProtocolsSupported = _CiiPduProtocolsSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10, 1, 8),
    _CiiPduProtocolsSupported_Type()
)
ciiPduProtocolsSupported.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciiPduProtocolsSupported.setStatus("current")
if mibBuilder.loadTexts:
    ciiPduProtocolsSupported.setDescription("The list of protocols supported by an adjacent system. This may be empty.")


class _CiiAdjState_Type(Integer32):
    """Custom type ciiAdjState based on Integer32"""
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
        *(("down", 1),
          ("initializing", 2),
          ("up", 3),
          ("failed", 4))
    )


_CiiAdjState_Type.__name__ = "Integer32"
_CiiAdjState_Object = MibScalar
ciiAdjState = _CiiAdjState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10, 1, 9),
    _CiiAdjState_Type()
)
ciiAdjState.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciiAdjState.setStatus("current")
if mibBuilder.loadTexts:
    ciiAdjState.setDescription("The current state of an adjacency.")
_CiiErrorOffset_Type = Unsigned32
_CiiErrorOffset_Object = MibScalar
ciiErrorOffset = _CiiErrorOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10, 1, 10),
    _CiiErrorOffset_Type()
)
ciiErrorOffset.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciiErrorOffset.setStatus("current")
if mibBuilder.loadTexts:
    ciiErrorOffset.setDescription("An offset to a problem in a PDU. If the problem is a malformed TLV, this points to the beginning of the TLV. If the problem is in the header, this points to the byte that is suspicious.")


class _CiiErrorTLVType_Type(Unsigned32):
    """Custom type ciiErrorTLVType based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiiErrorTLVType_Type.__name__ = "Unsigned32"
_CiiErrorTLVType_Object = MibScalar
ciiErrorTLVType = _CiiErrorTLVType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10, 1, 11),
    _CiiErrorTLVType_Type()
)
ciiErrorTLVType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciiErrorTLVType.setStatus("current")
if mibBuilder.loadTexts:
    ciiErrorTLVType.setDescription("The type for a malformed TLV.")
_CiiNotifManualAddress_Type = CiiOSINSAddress
_CiiNotifManualAddress_Object = MibScalar
ciiNotifManualAddress = _CiiNotifManualAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10, 1, 12),
    _CiiNotifManualAddress_Type()
)
ciiNotifManualAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciiNotifManualAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciiNotifManualAddress.setDescription("Manually configured area address used in this notification.")


class _CiiNotifIsLevelIndex_Type(Integer32):
    """Custom type ciiNotifIsLevelIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("level1IS", 1),
          ("level2IS", 2))
    )


_CiiNotifIsLevelIndex_Type.__name__ = "Integer32"
_CiiNotifIsLevelIndex_Object = MibScalar
ciiNotifIsLevelIndex = _CiiNotifIsLevelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 1, 10, 1, 13),
    _CiiNotifIsLevelIndex_Type()
)
ciiNotifIsLevelIndex.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciiNotifIsLevelIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciiNotifIsLevelIndex.setDescription("The index value used in this notification to indicate the system level.")
_CiscoIetfIsisMIBConform_ObjectIdentity = ObjectIdentity
ciscoIetfIsisMIBConform = _CiscoIetfIsisMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 2)
)
_CiscoIetfIsisMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIetfIsisMIBGroups = _CiscoIetfIsisMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 2, 1)
)
_CiscoIetfIsisMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIetfIsisMIBCompliances = _CiscoIetfIsisMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 2, 2)
)

# Managed Objects groups

ciscoIetfIsisSystemGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 2, 1, 1)
)
ciscoIetfIsisSystemGroup.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiSysVersion"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysType"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysID"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysMaxPathSplits"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysMaxLSPGenInt"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysPollESHelloRate"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysWaitTime"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysAdminState"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysL2toL1Leaking"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysMaxAge"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysLevelOrigLSPBuffSize"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysLevelMinLSPGenInt"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysLevelOverloadState"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysLevelSetOverload"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysLevelSetOverloadUntil"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysLevelMetricStyle"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysLevelSPFConsiders"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysLevelTEEnabled"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysReceiveLSPBufferSize"),
        ("CISCO-IETF-ISIS-MIB", "ciiManAreaAddrExistState"),
        ("CISCO-IETF-ISIS-MIB", "ciiAreaAddr"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysProtSuppExistState"),
        ("CISCO-IETF-ISIS-MIB", "ciiSummAddrExistState"),
        ("CISCO-IETF-ISIS-MIB", "ciiSummAddrMetric"),
        ("CISCO-IETF-ISIS-MIB", "ciiSummAddrFullMetric"),
        ("CISCO-IETF-ISIS-MIB", "ciiRedistributeAddrExistState"),
        ("CISCO-IETF-ISIS-MIB", "ciiRouterHostName"),
        ("CISCO-IETF-ISIS-MIB", "ciiRouterID"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysStatCorrLSPs"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysStatLSPDbaseOloads"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysStatManAddrDropFromAreas"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysStatAttmptToExMaxSeqNums"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysStatSeqNumSkips"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysStatOwnLSPPurges"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysStatIDFieldLenMismatches"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysStatPartChanges"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysStatSPFRuns"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysStatAuthTypeFails"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysStatAuthFails"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysStatLSPErrors"))
)
if mibBuilder.loadTexts:
    ciscoIetfIsisSystemGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfIsisSystemGroup.setDescription("The collections of objects used to manage an IS-IS router.")

ciscoIetfIsisCircuitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 2, 1, 2)
)
ciscoIetfIsisCircuitGroup.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNextCircIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfSubIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircAdminState"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircExistState"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircType"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircExtDomain"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircAdjChanges"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircNumAdj"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircInitFails"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircRejAdjs"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIDFieldLenMismatches"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircMaxAreaAddrMismatches"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircAuthTypeFails"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircAuthFails"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLANDesISChanges"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLevel"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircPassiveCircuit"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircMeshGroupEnabled"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircMeshGroup"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircSmallHellos"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLastUpTime"),
        ("CISCO-IETF-ISIS-MIB", "ciiCirc3WayEnabled"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircExtendedCircID"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLevelMetric"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLevelWideMetric"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLevelISPriority"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLevelIDOctet"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLevelID"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLevelDesIS"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLevelHelloMultiplier"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLevelHelloTimer"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLevelDRHelloTimer"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLevelLSPThrottle"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLevelMinLSPRetransInt"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLevelCSNPInterval"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircLevelPartSNPInterval"))
)
if mibBuilder.loadTexts:
    ciscoIetfIsisCircuitGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfIsisCircuitGroup.setDescription("The collection of objects used to describe in IS-IS Circuit.")

ciscoIetfIsisISAdjGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 2, 1, 3)
)
ciscoIetfIsisISAdjGroup.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiISAdjState"),
        ("CISCO-IETF-ISIS-MIB", "ciiISAdj3WayState"),
        ("CISCO-IETF-ISIS-MIB", "ciiISAdjNeighSNPAAddress"),
        ("CISCO-IETF-ISIS-MIB", "ciiISAdjNeighSysType"),
        ("CISCO-IETF-ISIS-MIB", "ciiISAdjNeighSysID"),
        ("CISCO-IETF-ISIS-MIB", "ciiISAdjNbrExtendedCircID"),
        ("CISCO-IETF-ISIS-MIB", "ciiISAdjUsage"),
        ("CISCO-IETF-ISIS-MIB", "ciiISAdjHoldTimer"),
        ("CISCO-IETF-ISIS-MIB", "ciiISAdjNeighPriority"),
        ("CISCO-IETF-ISIS-MIB", "ciiISAdjLastUpTime"),
        ("CISCO-IETF-ISIS-MIB", "ciiISAdjAreaAddress"),
        ("CISCO-IETF-ISIS-MIB", "ciiISAdjIPAddrType"),
        ("CISCO-IETF-ISIS-MIB", "ciiISAdjIPAddrAddress"),
        ("CISCO-IETF-ISIS-MIB", "ciiISAdjProtSuppProtocol"))
)
if mibBuilder.loadTexts:
    ciscoIetfIsisISAdjGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfIsisISAdjGroup.setDescription("The collections of objects used to manage an IS-IS Adjacency.")

ciscoIetfIsisNotifObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 2, 1, 4)
)
ciscoIetfIsisNotifObjectGroup.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiPduLspId"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduFragment"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduFieldLen"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduMaxAreaAddress"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduProtocolVersion"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduLspSize"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduOriginatingBufferSize"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduProtocolsSupported"),
        ("CISCO-IETF-ISIS-MIB", "ciiAdjState"),
        ("CISCO-IETF-ISIS-MIB", "ciiErrorOffset"),
        ("CISCO-IETF-ISIS-MIB", "ciiErrorTLVType"),
        ("CISCO-IETF-ISIS-MIB", "ciiNotifManualAddress"),
        ("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"))
)
if mibBuilder.loadTexts:
    ciscoIetfIsisNotifObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfIsisNotifObjectGroup.setDescription("The objects used to record notification parameters.")

ciscoIetfIsisISPDUCounterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 2, 1, 6)
)
ciscoIetfIsisISPDUCounterGroup.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiPacketCountIIHellos"),
        ("CISCO-IETF-ISIS-MIB", "ciiPacketCountISHellos"),
        ("CISCO-IETF-ISIS-MIB", "ciiPacketCountESHellos"),
        ("CISCO-IETF-ISIS-MIB", "ciiPacketCountLSPs"),
        ("CISCO-IETF-ISIS-MIB", "ciiPacketCountCSNPs"),
        ("CISCO-IETF-ISIS-MIB", "ciiPacketCountPSNPs"),
        ("CISCO-IETF-ISIS-MIB", "ciiPacketCountUnknowns"))
)
if mibBuilder.loadTexts:
    ciscoIetfIsisISPDUCounterGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfIsisISPDUCounterGroup.setDescription("The collections of objects used to count protocol PDUs.")

ciscoIetfIsisRATableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 2, 1, 7)
)
ciscoIetfIsisRATableGroup.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiRAExistState"),
        ("CISCO-IETF-ISIS-MIB", "ciiRAAdminState"),
        ("CISCO-IETF-ISIS-MIB", "ciiRAAddrPrefix"),
        ("CISCO-IETF-ISIS-MIB", "ciiRAMapType"),
        ("CISCO-IETF-ISIS-MIB", "ciiRAMetric"),
        ("CISCO-IETF-ISIS-MIB", "ciiRAMetricType"),
        ("CISCO-IETF-ISIS-MIB", "ciiRASNPAAddress"),
        ("CISCO-IETF-ISIS-MIB", "ciiRASNPAMask"),
        ("CISCO-IETF-ISIS-MIB", "ciiRASNPAPrefix"),
        ("CISCO-IETF-ISIS-MIB", "ciiRAType"))
)
if mibBuilder.loadTexts:
    ciscoIetfIsisRATableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfIsisRATableGroup.setDescription("The collections of objects used to manage the reachable NSAP prefixes.")

ciscoIetfIsisISIPRADestGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 2, 1, 8)
)
ciscoIetfIsisISIPRADestGroup.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiIPRANextHopType"),
        ("CISCO-IETF-ISIS-MIB", "ciiIPRANextHop"),
        ("CISCO-IETF-ISIS-MIB", "ciiIPRAType"),
        ("CISCO-IETF-ISIS-MIB", "ciiIPRAExistState"),
        ("CISCO-IETF-ISIS-MIB", "ciiIPRAAdminState"),
        ("CISCO-IETF-ISIS-MIB", "ciiIPRAMetric"),
        ("CISCO-IETF-ISIS-MIB", "ciiIPRAFullMetric"),
        ("CISCO-IETF-ISIS-MIB", "ciiIPRAMetricType"),
        ("CISCO-IETF-ISIS-MIB", "ciiIPRASNPAAddress"),
        ("CISCO-IETF-ISIS-MIB", "ciiIPRASourceType"))
)
if mibBuilder.loadTexts:
    ciscoIetfIsisISIPRADestGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfIsisISIPRADestGroup.setDescription("The collections of objects used to manage configured IP addresses.")

ciscoIetfIsisLSPGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 2, 1, 9)
)
ciscoIetfIsisLSPGroup.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiLSPSeq"),
        ("CISCO-IETF-ISIS-MIB", "ciiLSPZeroLife"),
        ("CISCO-IETF-ISIS-MIB", "ciiLSPChecksum"),
        ("CISCO-IETF-ISIS-MIB", "ciiLSPLifetimeRemain"),
        ("CISCO-IETF-ISIS-MIB", "ciiLSPPDULength"),
        ("CISCO-IETF-ISIS-MIB", "ciiLSPAttributes"),
        ("CISCO-IETF-ISIS-MIB", "ciiLSPTLVSeq"),
        ("CISCO-IETF-ISIS-MIB", "ciiLSPTLVChecksum"),
        ("CISCO-IETF-ISIS-MIB", "ciiLSPTLVType"),
        ("CISCO-IETF-ISIS-MIB", "ciiLSPTLVLen"),
        ("CISCO-IETF-ISIS-MIB", "ciiLSPTLVValue"))
)
if mibBuilder.loadTexts:
    ciscoIetfIsisLSPGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIetfIsisLSPGroup.setDescription("The collections of objects used to observe the LSP Data Base.")


# Notification objects

ciiDatabaseOverload = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 1)
)
ciiDatabaseOverload.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiSysLevelOverloadState"))
)
if mibBuilder.loadTexts:
    ciiDatabaseOverload.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiDatabaseOverload.setDescription("This notification is generated when the system enters or leaves the Overload state. The number of times this has be generated and cleared is kept track of by ciiSysStatLSPDbaseOloads.")

ciiManualAddressDrops = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 2)
)
ciiManualAddressDrops.setObjects(
    ("CISCO-IETF-ISIS-MIB", "ciiNotifManualAddress")
)
if mibBuilder.loadTexts:
    ciiManualAddressDrops.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiManualAddressDrops.setDescription("This notification is generated when one of the manual areaAddresses assigned to this system is ignored when computing routes. The object ciiNotifManualAddress describes the area that has been dropped. The number of times this event has been generated is counted by ciiSysStatManAddrDropFromAreas. This notification is edge triggered, and should not be regenerated until an address that was used in the previous computation has been dropped.")

ciiCorruptedLSPDetected = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 3)
)
ciiCorruptedLSPDetected.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduLspId"))
)
if mibBuilder.loadTexts:
    ciiCorruptedLSPDetected.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiCorruptedLSPDetected.setDescription("This notification is generated when we find that an LSP that was stored in memory has become corrupted. The number of times this has been generated is counted by ciiSysStatCorrLSPs. We forward an LSP ID. We may have independent knowledge of the ID, but in some implementations there is a chance that the ID itself will be corrupted.")

ciiAttemptToExceedMaxSequence = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 4)
)
ciiAttemptToExceedMaxSequence.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduLspId"))
)
if mibBuilder.loadTexts:
    ciiAttemptToExceedMaxSequence.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiAttemptToExceedMaxSequence.setDescription("When the sequence number on an LSP we generate wraps the 32 bit sequence counter, we purge and wait to re-announce this information. This notification describes that event. Since these should not be generated rapidly, we generate an event each time this happens. While the first 6 bytes of the LSPID are ours, the other two contain useful information.")

ciiIDLenMismatch = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 5)
)
ciiIDLenMismatch.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduFieldLen"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduFragment"))
)
if mibBuilder.loadTexts:
    ciiIDLenMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiIDLenMismatch.setDescription("A notification sent when we receive a PDU with a different value of the System ID Length. This notification includes an index to identify the circuit where we saw the PDU and the header of the PDU which may help a network manager identify the source of the confusion. This should be an edge-triggered notification. We should not send a second notification about PDUs received on the same circuit.")

ciiMaxAreaAddressesMismatch = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 6)
)
ciiMaxAreaAddressesMismatch.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduMaxAreaAddress"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduFragment"))
)
if mibBuilder.loadTexts:
    ciiMaxAreaAddressesMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiMaxAreaAddressesMismatch.setDescription("A notification sent when we receive a PDU with a different value of the Maximum Area Addresses. This notification includes the header of the packet, which may help a network manager identify the source of the confusion. This should be an edge-triggered notification. We should not send a second notification about PDUs received from the same circuit.")

ciiOwnLSPPurge = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 7)
)
ciiOwnLSPPurge.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduLspId"))
)
if mibBuilder.loadTexts:
    ciiOwnLSPPurge.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiOwnLSPPurge.setDescription("A notification sent when we receive a PDU with our systemID and zero age. This notification includes the circuit Index and router ID from the LSP, if available, which may help a network manager identify the source of the confusion.")

ciiSequenceNumberSkip = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 8)
)
ciiSequenceNumberSkip.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduLspId"))
)
if mibBuilder.loadTexts:
    ciiSequenceNumberSkip.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiSequenceNumberSkip.setDescription("When we receive an LSP with our System ID and different contents, we may need to reissue the LSP with a higher sequence number. We send this notification if we need to increase the sequence number by more than one. If two Intermediate Systems are configured with the same System ID, this notification will fire.")

ciiAuthenticationTypeFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 9)
)
ciiAuthenticationTypeFailure.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduFragment"))
)
if mibBuilder.loadTexts:
    ciiAuthenticationTypeFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiAuthenticationTypeFailure.setDescription("A notification sent when we receive a PDU with the wrong authentication type field. This notification includes the header of the packet, which may help a network manager identify the source of the confusion. This should be an edge-triggered notification. We should not send a second notification about PDUs received from the same circuit.")

ciiAuthenticationFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 10)
)
ciiAuthenticationFailure.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduFragment"))
)
if mibBuilder.loadTexts:
    ciiAuthenticationFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiAuthenticationFailure.setDescription("A notification sent when we receive a PDU with incorrect authentication information field. This notification includes the header of the packet, which may help a network manager identify the source of the confusion. This should be an edge-triggered notification. We should not send a second notification about PDUs received from the same circuit.")

ciiVersionSkew = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 11)
)
ciiVersionSkew.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduProtocolVersion"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduFragment"))
)
if mibBuilder.loadTexts:
    ciiVersionSkew.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiVersionSkew.setDescription("A notification sent when we receive a Hello PDU from an IS running a different version of the protocol. This notification includes the header of the packet, which may help a network manager identify the source of the confusion. This should be an edge-triggered notification. We should not send a second notification about PDUs received from the same circuit.")

ciiAreaMismatch = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 12)
)
ciiAreaMismatch.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduFragment"))
)
if mibBuilder.loadTexts:
    ciiAreaMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiAreaMismatch.setDescription("A notification sent when we receive a Hello PDU from an IS which does not share any area address. This notification includes the header of the packet, which may help a network manager identify the source of the confusion. This should be an edge-triggered notification. We should not send a second notification about PDUs received from the same circuit.")

ciiRejectedAdjacency = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 13)
)
ciiRejectedAdjacency.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduFragment"))
)
if mibBuilder.loadTexts:
    ciiRejectedAdjacency.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiRejectedAdjacency.setDescription("A notification sent when we receive a Hello PDU from an IS, but do not establish an adjacency for some reason. This should be an edge-triggered notification. We should not send a second notification about PDUs received from the circuit.")

ciiLSPTooLargeToPropagate = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 14)
)
ciiLSPTooLargeToPropagate.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduLspSize"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduLspId"))
)
if mibBuilder.loadTexts:
    ciiLSPTooLargeToPropagate.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiLSPTooLargeToPropagate.setDescription("A notification sent when we attempt to propagate an LSP which is larger than the dataLinkBlockSize for the circuit. This should be an edge-triggered notification. We should not send a second notification about PDUs received from the same circuit.")

ciiOrigLSPBuffSizeMismatch = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 15)
)
ciiOrigLSPBuffSizeMismatch.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduLspId"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduOriginatingBufferSize"))
)
if mibBuilder.loadTexts:
    ciiOrigLSPBuffSizeMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiOrigLSPBuffSizeMismatch.setDescription("A notification sent when a Level 1 LSP or Level 2 LSP is received which is larger than the local value for ciiSysLevelOrigLSPBuffSize, or when an LSP is received containing the originatingLSPBufferSize option and the value in the PDU option field does not match the local value for ciiSysLevelOrigLSPBuffSize. We pass up the size from the option field or the size of the LSP that exceeds our configuration. This should be an edge-triggered notification. We should not send a second notification about PDUs received from the same circuit.")

ciiProtocolsSupportedMismatch = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 16)
)
ciiProtocolsSupportedMismatch.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduProtocolsSupported"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduLspId"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduFragment"))
)
if mibBuilder.loadTexts:
    ciiProtocolsSupportedMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiProtocolsSupportedMismatch.setDescription("A notification sent when a non-pseudonode segment 0 LSP is received that has no matching protocols supported. This may be because the system does not generate the field, or because there are no common elements. The list of protocols supported should be included in the notification: it may be empty if the TLV is not supported, or if the TLV is empty. This should be an edge-triggered notification. We should not send a second notification about PDUs received from the same circuit.")

ciiAdjacencyChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 17)
)
ciiAdjacencyChange.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduLspId"),
        ("CISCO-IETF-ISIS-MIB", "ciiAdjState"))
)
if mibBuilder.loadTexts:
    ciiAdjacencyChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiAdjacencyChange.setDescription("A notification sent when an adjacency changes state, entering or leaving state up. The first 6 bytes of the ciiPduLspId are the SystemID of the adjacent IS. The ciiAdjState is the new state of the adjacency.")

ciiLSPErrorDetected = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 0, 18)
)
ciiLSPErrorDetected.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiNotifIsLevelIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduLspId"),
        ("CISCO-IETF-ISIS-MIB", "ciiCircIfIndex"),
        ("CISCO-IETF-ISIS-MIB", "ciiPduFragment"),
        ("CISCO-IETF-ISIS-MIB", "ciiErrorOffset"),
        ("CISCO-IETF-ISIS-MIB", "ciiErrorTLVType"))
)
if mibBuilder.loadTexts:
    ciiLSPErrorDetected.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciiLSPErrorDetected.setDescription("This notification is generated when we receive an LSP with a parse error. The ciiCircIfIndex holds in index of the circuit on which the PDU arrived. The ciiPduFragment holds start of the LSP, and the ciiErrorOffset points to the problem. If the problem is a mal-formed TLV, ciiErrorOffset points to start of the TLV and ciiErrorTLVType holds the value of the type. If the problem is with the LSP header, ciiErrorOffset points to the suspicious byte. The number of such LSPs is accumulated in ciiSysStatLSPErrors.")


# Notifications groups

ciscoIetfIsisNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 2, 1, 5)
)
ciscoIetfIsisNotificationGroup.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciiDatabaseOverload"),
        ("CISCO-IETF-ISIS-MIB", "ciiManualAddressDrops"),
        ("CISCO-IETF-ISIS-MIB", "ciiCorruptedLSPDetected"),
        ("CISCO-IETF-ISIS-MIB", "ciiAttemptToExceedMaxSequence"),
        ("CISCO-IETF-ISIS-MIB", "ciiIDLenMismatch"),
        ("CISCO-IETF-ISIS-MIB", "ciiMaxAreaAddressesMismatch"),
        ("CISCO-IETF-ISIS-MIB", "ciiOwnLSPPurge"),
        ("CISCO-IETF-ISIS-MIB", "ciiSequenceNumberSkip"),
        ("CISCO-IETF-ISIS-MIB", "ciiAuthenticationTypeFailure"),
        ("CISCO-IETF-ISIS-MIB", "ciiAuthenticationFailure"),
        ("CISCO-IETF-ISIS-MIB", "ciiVersionSkew"),
        ("CISCO-IETF-ISIS-MIB", "ciiAreaMismatch"),
        ("CISCO-IETF-ISIS-MIB", "ciiRejectedAdjacency"),
        ("CISCO-IETF-ISIS-MIB", "ciiLSPTooLargeToPropagate"),
        ("CISCO-IETF-ISIS-MIB", "ciiOrigLSPBuffSizeMismatch"),
        ("CISCO-IETF-ISIS-MIB", "ciiProtocolsSupportedMismatch"),
        ("CISCO-IETF-ISIS-MIB", "ciiAdjacencyChange"),
        ("CISCO-IETF-ISIS-MIB", "ciiLSPErrorDetected"))
)
if mibBuilder.loadTexts:
    ciscoIetfIsisNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIetfIsisNotificationGroup.setDescription("The collections of notifications sent by an IS.")


# Agent capabilities


# Module compliance

ciscoIetfIsisMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 2, 2, 1)
)
ciscoIetfIsisMIBCompliance.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciscoIetfIsisSystemGroup"),
        ("CISCO-IETF-ISIS-MIB", "ciscoIetfIsisCircuitGroup"),
        ("CISCO-IETF-ISIS-MIB", "ciscoIetfIsisISAdjGroup"),
        ("CISCO-IETF-ISIS-MIB", "ciscoIetfIsisNotifObjectGroup"),
        ("CISCO-IETF-ISIS-MIB", "ciscoIetfIsisNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoIetfIsisMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIetfIsisMIBCompliance.setDescription("The compliance statement for agents that support the IS-IS MIB")

ciscoIetfIsisMIBAdvCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 118, 2, 2, 2)
)
ciscoIetfIsisMIBAdvCompliance.setObjects(
      *(("CISCO-IETF-ISIS-MIB", "ciscoIetfIsisSystemGroup"),
        ("CISCO-IETF-ISIS-MIB", "ciscoIetfIsisCircuitGroup"),
        ("CISCO-IETF-ISIS-MIB", "ciscoIetfIsisISAdjGroup"),
        ("CISCO-IETF-ISIS-MIB", "ciscoIetfIsisNotifObjectGroup"),
        ("CISCO-IETF-ISIS-MIB", "ciscoIetfIsisNotificationGroup"),
        ("CISCO-IETF-ISIS-MIB", "ciscoIetfIsisISPDUCounterGroup"),
        ("CISCO-IETF-ISIS-MIB", "ciscoIetfIsisRATableGroup"),
        ("CISCO-IETF-ISIS-MIB", "ciscoIetfIsisISIPRADestGroup"),
        ("CISCO-IETF-ISIS-MIB", "ciscoIetfIsisLSPGroup"))
)
if mibBuilder.loadTexts:
    ciscoIetfIsisMIBAdvCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIetfIsisMIBAdvCompliance.setDescription("The compliance statement for agents that support the IS-IS MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-ISIS-MIB",
    **{"CiiOSINSAddress": CiiOSINSAddress,
       "CiiSystemID": CiiSystemID,
       "CiiLinkStatePDUID": CiiLinkStatePDUID,
       "CiiAdminState": CiiAdminState,
       "CiiLSPBuffSize": CiiLSPBuffSize,
       "CiiLevelState": CiiLevelState,
       "CiiSupportedProtocol": CiiSupportedProtocol,
       "CiiDefaultMetric": CiiDefaultMetric,
       "CiiWideMetric": CiiWideMetric,
       "CiiFullMetric": CiiFullMetric,
       "CiiMetricType": CiiMetricType,
       "CiiMetricStyle": CiiMetricStyle,
       "CiiISLevel": CiiISLevel,
       "CiiPDUHeader": CiiPDUHeader,
       "CiiCircuitID": CiiCircuitID,
       "CiiISPriority": CiiISPriority,
       "CiiUnsigned16TC": CiiUnsigned16TC,
       "CiiUnsigned8TC": CiiUnsigned8TC,
       "ciscoIetfIsisMIB": ciscoIetfIsisMIB,
       "ciscoIetfIsisMIBNotifs": ciscoIetfIsisMIBNotifs,
       "ciiDatabaseOverload": ciiDatabaseOverload,
       "ciiManualAddressDrops": ciiManualAddressDrops,
       "ciiCorruptedLSPDetected": ciiCorruptedLSPDetected,
       "ciiAttemptToExceedMaxSequence": ciiAttemptToExceedMaxSequence,
       "ciiIDLenMismatch": ciiIDLenMismatch,
       "ciiMaxAreaAddressesMismatch": ciiMaxAreaAddressesMismatch,
       "ciiOwnLSPPurge": ciiOwnLSPPurge,
       "ciiSequenceNumberSkip": ciiSequenceNumberSkip,
       "ciiAuthenticationTypeFailure": ciiAuthenticationTypeFailure,
       "ciiAuthenticationFailure": ciiAuthenticationFailure,
       "ciiVersionSkew": ciiVersionSkew,
       "ciiAreaMismatch": ciiAreaMismatch,
       "ciiRejectedAdjacency": ciiRejectedAdjacency,
       "ciiLSPTooLargeToPropagate": ciiLSPTooLargeToPropagate,
       "ciiOrigLSPBuffSizeMismatch": ciiOrigLSPBuffSizeMismatch,
       "ciiProtocolsSupportedMismatch": ciiProtocolsSupportedMismatch,
       "ciiAdjacencyChange": ciiAdjacencyChange,
       "ciiLSPErrorDetected": ciiLSPErrorDetected,
       "ciscoIetfIsisMIBObjects": ciscoIetfIsisMIBObjects,
       "ciiSystem": ciiSystem,
       "ciiSysObject": ciiSysObject,
       "ciiSysVersion": ciiSysVersion,
       "ciiSysType": ciiSysType,
       "ciiSysID": ciiSysID,
       "ciiSysMaxPathSplits": ciiSysMaxPathSplits,
       "ciiSysMaxLSPGenInt": ciiSysMaxLSPGenInt,
       "ciiSysPollESHelloRate": ciiSysPollESHelloRate,
       "ciiSysWaitTime": ciiSysWaitTime,
       "ciiSysAdminState": ciiSysAdminState,
       "ciiSysL2toL1Leaking": ciiSysL2toL1Leaking,
       "ciiSysMaxAge": ciiSysMaxAge,
       "ciiSysReceiveLSPBufferSize": ciiSysReceiveLSPBufferSize,
       "ciiManAreaAddrTable": ciiManAreaAddrTable,
       "ciiManAreaAddrEntry": ciiManAreaAddrEntry,
       "ciiManAreaAddr": ciiManAreaAddr,
       "ciiManAreaAddrExistState": ciiManAreaAddrExistState,
       "ciiAreaAddrTable": ciiAreaAddrTable,
       "ciiAreaAddrEntry": ciiAreaAddrEntry,
       "ciiAreaAddr": ciiAreaAddr,
       "ciiSysProtSuppTable": ciiSysProtSuppTable,
       "ciiSysProtSuppEntry": ciiSysProtSuppEntry,
       "ciiSysProtSuppProtocol": ciiSysProtSuppProtocol,
       "ciiSysProtSuppExistState": ciiSysProtSuppExistState,
       "ciiSummAddrTable": ciiSummAddrTable,
       "ciiSummAddrEntry": ciiSummAddrEntry,
       "ciiSummAddressType": ciiSummAddressType,
       "ciiSummAddress": ciiSummAddress,
       "ciiSummAddrPrefixLen": ciiSummAddrPrefixLen,
       "ciiSummAddrExistState": ciiSummAddrExistState,
       "ciiSummAddrMetric": ciiSummAddrMetric,
       "ciiSummAddrFullMetric": ciiSummAddrFullMetric,
       "ciiRedistributeAddrTable": ciiRedistributeAddrTable,
       "ciiRedistributeAddrEntry": ciiRedistributeAddrEntry,
       "ciiRedistributeAddrType": ciiRedistributeAddrType,
       "ciiRedistributeAddrAddress": ciiRedistributeAddrAddress,
       "ciiRedistributeAddrPrefixLen": ciiRedistributeAddrPrefixLen,
       "ciiRedistributeAddrExistState": ciiRedistributeAddrExistState,
       "ciiRouterTable": ciiRouterTable,
       "ciiRouterEntry": ciiRouterEntry,
       "ciiRouterSysID": ciiRouterSysID,
       "ciiRouterLevel": ciiRouterLevel,
       "ciiRouterHostName": ciiRouterHostName,
       "ciiRouterID": ciiRouterID,
       "ciiSysLevel": ciiSysLevel,
       "ciiSysLevelTable": ciiSysLevelTable,
       "ciiSysLevelEntry": ciiSysLevelEntry,
       "ciiSysLevelIndex": ciiSysLevelIndex,
       "ciiSysLevelOrigLSPBuffSize": ciiSysLevelOrigLSPBuffSize,
       "ciiSysLevelMinLSPGenInt": ciiSysLevelMinLSPGenInt,
       "ciiSysLevelOverloadState": ciiSysLevelOverloadState,
       "ciiSysLevelSetOverload": ciiSysLevelSetOverload,
       "ciiSysLevelSetOverloadUntil": ciiSysLevelSetOverloadUntil,
       "ciiSysLevelMetricStyle": ciiSysLevelMetricStyle,
       "ciiSysLevelSPFConsiders": ciiSysLevelSPFConsiders,
       "ciiSysLevelTEEnabled": ciiSysLevelTEEnabled,
       "ciiCirc": ciiCirc,
       "ciiNextCircIndex": ciiNextCircIndex,
       "ciiCircTable": ciiCircTable,
       "ciiCircEntry": ciiCircEntry,
       "ciiCircIndex": ciiCircIndex,
       "ciiCircIfIndex": ciiCircIfIndex,
       "ciiCircIfSubIndex": ciiCircIfSubIndex,
       "ciiCircAdminState": ciiCircAdminState,
       "ciiCircExistState": ciiCircExistState,
       "ciiCircType": ciiCircType,
       "ciiCircExtDomain": ciiCircExtDomain,
       "ciiCircLevel": ciiCircLevel,
       "ciiCircPassiveCircuit": ciiCircPassiveCircuit,
       "ciiCircMeshGroupEnabled": ciiCircMeshGroupEnabled,
       "ciiCircMeshGroup": ciiCircMeshGroup,
       "ciiCircSmallHellos": ciiCircSmallHellos,
       "ciiCircLastUpTime": ciiCircLastUpTime,
       "ciiCirc3WayEnabled": ciiCirc3WayEnabled,
       "ciiCircExtendedCircID": ciiCircExtendedCircID,
       "ciiCircLevelValues": ciiCircLevelValues,
       "ciiCircLevelTable": ciiCircLevelTable,
       "ciiCircLevelEntry": ciiCircLevelEntry,
       "ciiCircLevelIndex": ciiCircLevelIndex,
       "ciiCircLevelMetric": ciiCircLevelMetric,
       "ciiCircLevelWideMetric": ciiCircLevelWideMetric,
       "ciiCircLevelISPriority": ciiCircLevelISPriority,
       "ciiCircLevelIDOctet": ciiCircLevelIDOctet,
       "ciiCircLevelID": ciiCircLevelID,
       "ciiCircLevelDesIS": ciiCircLevelDesIS,
       "ciiCircLevelHelloMultiplier": ciiCircLevelHelloMultiplier,
       "ciiCircLevelHelloTimer": ciiCircLevelHelloTimer,
       "ciiCircLevelDRHelloTimer": ciiCircLevelDRHelloTimer,
       "ciiCircLevelLSPThrottle": ciiCircLevelLSPThrottle,
       "ciiCircLevelMinLSPRetransInt": ciiCircLevelMinLSPRetransInt,
       "ciiCircLevelCSNPInterval": ciiCircLevelCSNPInterval,
       "ciiCircLevelPartSNPInterval": ciiCircLevelPartSNPInterval,
       "ciiCounters": ciiCounters,
       "ciiSystemCounterTable": ciiSystemCounterTable,
       "ciiSystemCounterEntry": ciiSystemCounterEntry,
       "ciiSysStatLevel": ciiSysStatLevel,
       "ciiSysStatCorrLSPs": ciiSysStatCorrLSPs,
       "ciiSysStatAuthTypeFails": ciiSysStatAuthTypeFails,
       "ciiSysStatAuthFails": ciiSysStatAuthFails,
       "ciiSysStatLSPDbaseOloads": ciiSysStatLSPDbaseOloads,
       "ciiSysStatManAddrDropFromAreas": ciiSysStatManAddrDropFromAreas,
       "ciiSysStatAttmptToExMaxSeqNums": ciiSysStatAttmptToExMaxSeqNums,
       "ciiSysStatSeqNumSkips": ciiSysStatSeqNumSkips,
       "ciiSysStatOwnLSPPurges": ciiSysStatOwnLSPPurges,
       "ciiSysStatIDFieldLenMismatches": ciiSysStatIDFieldLenMismatches,
       "ciiSysStatPartChanges": ciiSysStatPartChanges,
       "ciiSysStatSPFRuns": ciiSysStatSPFRuns,
       "ciiSysStatLSPErrors": ciiSysStatLSPErrors,
       "ciiCircuitCounterTable": ciiCircuitCounterTable,
       "ciiCircuitCounterEntry": ciiCircuitCounterEntry,
       "ciiCircuitType": ciiCircuitType,
       "ciiCircAdjChanges": ciiCircAdjChanges,
       "ciiCircNumAdj": ciiCircNumAdj,
       "ciiCircInitFails": ciiCircInitFails,
       "ciiCircRejAdjs": ciiCircRejAdjs,
       "ciiCircIDFieldLenMismatches": ciiCircIDFieldLenMismatches,
       "ciiCircMaxAreaAddrMismatches": ciiCircMaxAreaAddrMismatches,
       "ciiCircAuthTypeFails": ciiCircAuthTypeFails,
       "ciiCircAuthFails": ciiCircAuthFails,
       "ciiCircLANDesISChanges": ciiCircLANDesISChanges,
       "ciiPacketCounterTable": ciiPacketCounterTable,
       "ciiPacketCounterEntry": ciiPacketCounterEntry,
       "ciiPacketCountLevel": ciiPacketCountLevel,
       "ciiPacketCountDirection": ciiPacketCountDirection,
       "ciiPacketCountIIHellos": ciiPacketCountIIHellos,
       "ciiPacketCountISHellos": ciiPacketCountISHellos,
       "ciiPacketCountESHellos": ciiPacketCountESHellos,
       "ciiPacketCountLSPs": ciiPacketCountLSPs,
       "ciiPacketCountCSNPs": ciiPacketCountCSNPs,
       "ciiPacketCountPSNPs": ciiPacketCountPSNPs,
       "ciiPacketCountUnknowns": ciiPacketCountUnknowns,
       "ciiISAdj": ciiISAdj,
       "ciiISAdjTable": ciiISAdjTable,
       "ciiISAdjEntry": ciiISAdjEntry,
       "ciiISAdjIndex": ciiISAdjIndex,
       "ciiISAdjState": ciiISAdjState,
       "ciiISAdj3WayState": ciiISAdj3WayState,
       "ciiISAdjNeighSNPAAddress": ciiISAdjNeighSNPAAddress,
       "ciiISAdjNeighSysType": ciiISAdjNeighSysType,
       "ciiISAdjNeighSysID": ciiISAdjNeighSysID,
       "ciiISAdjNbrExtendedCircID": ciiISAdjNbrExtendedCircID,
       "ciiISAdjUsage": ciiISAdjUsage,
       "ciiISAdjHoldTimer": ciiISAdjHoldTimer,
       "ciiISAdjNeighPriority": ciiISAdjNeighPriority,
       "ciiISAdjLastUpTime": ciiISAdjLastUpTime,
       "ciiISAdjAreaAddrTable": ciiISAdjAreaAddrTable,
       "ciiISAdjAreaAddrEntry": ciiISAdjAreaAddrEntry,
       "ciiISAdjAreaAddrIndex": ciiISAdjAreaAddrIndex,
       "ciiISAdjAreaAddress": ciiISAdjAreaAddress,
       "ciiISAdjIPAddrTable": ciiISAdjIPAddrTable,
       "ciiISAdjIPAddrEntry": ciiISAdjIPAddrEntry,
       "ciiISAdjIPAddrIndex": ciiISAdjIPAddrIndex,
       "ciiISAdjIPAddrType": ciiISAdjIPAddrType,
       "ciiISAdjIPAddrAddress": ciiISAdjIPAddrAddress,
       "ciiISAdjProtSuppTable": ciiISAdjProtSuppTable,
       "ciiISAdjProtSuppEntry": ciiISAdjProtSuppEntry,
       "ciiISAdjProtSuppProtocol": ciiISAdjProtSuppProtocol,
       "ciiReachAddr": ciiReachAddr,
       "ciiRATable": ciiRATable,
       "ciiRAEntry": ciiRAEntry,
       "ciiRAIndex": ciiRAIndex,
       "ciiRAExistState": ciiRAExistState,
       "ciiRAAdminState": ciiRAAdminState,
       "ciiRAAddrPrefix": ciiRAAddrPrefix,
       "ciiRAMapType": ciiRAMapType,
       "ciiRAMetric": ciiRAMetric,
       "ciiRAMetricType": ciiRAMetricType,
       "ciiRASNPAAddress": ciiRASNPAAddress,
       "ciiRASNPAMask": ciiRASNPAMask,
       "ciiRASNPAPrefix": ciiRASNPAPrefix,
       "ciiRAType": ciiRAType,
       "ciiIPReachAddr": ciiIPReachAddr,
       "ciiIPRATable": ciiIPRATable,
       "ciiIPRAEntry": ciiIPRAEntry,
       "ciiIPRADestType": ciiIPRADestType,
       "ciiIPRADest": ciiIPRADest,
       "ciiIPRADestPrefixLen": ciiIPRADestPrefixLen,
       "ciiIPRANextHopIndex": ciiIPRANextHopIndex,
       "ciiIPRANextHopType": ciiIPRANextHopType,
       "ciiIPRANextHop": ciiIPRANextHop,
       "ciiIPRAType": ciiIPRAType,
       "ciiIPRAExistState": ciiIPRAExistState,
       "ciiIPRAAdminState": ciiIPRAAdminState,
       "ciiIPRAMetric": ciiIPRAMetric,
       "ciiIPRAMetricType": ciiIPRAMetricType,
       "ciiIPRAFullMetric": ciiIPRAFullMetric,
       "ciiIPRASNPAAddress": ciiIPRASNPAAddress,
       "ciiIPRASourceType": ciiIPRASourceType,
       "ciiLSPDataBase": ciiLSPDataBase,
       "ciiLSPSummaryTable": ciiLSPSummaryTable,
       "ciiLSPSummaryEntry": ciiLSPSummaryEntry,
       "ciiLSPLevel": ciiLSPLevel,
       "ciiLSPID": ciiLSPID,
       "ciiLSPSeq": ciiLSPSeq,
       "ciiLSPZeroLife": ciiLSPZeroLife,
       "ciiLSPChecksum": ciiLSPChecksum,
       "ciiLSPLifetimeRemain": ciiLSPLifetimeRemain,
       "ciiLSPPDULength": ciiLSPPDULength,
       "ciiLSPAttributes": ciiLSPAttributes,
       "ciiLSPTLVTable": ciiLSPTLVTable,
       "ciiLSPTLVEntry": ciiLSPTLVEntry,
       "ciiLSPTLVIndex": ciiLSPTLVIndex,
       "ciiLSPTLVSeq": ciiLSPTLVSeq,
       "ciiLSPTLVChecksum": ciiLSPTLVChecksum,
       "ciiLSPTLVType": ciiLSPTLVType,
       "ciiLSPTLVLen": ciiLSPTLVLen,
       "ciiLSPTLVValue": ciiLSPTLVValue,
       "ciiNotification": ciiNotification,
       "ciiNotificationEntry": ciiNotificationEntry,
       "ciiPduLspId": ciiPduLspId,
       "ciiPduFragment": ciiPduFragment,
       "ciiPduFieldLen": ciiPduFieldLen,
       "ciiPduMaxAreaAddress": ciiPduMaxAreaAddress,
       "ciiPduProtocolVersion": ciiPduProtocolVersion,
       "ciiPduLspSize": ciiPduLspSize,
       "ciiPduOriginatingBufferSize": ciiPduOriginatingBufferSize,
       "ciiPduProtocolsSupported": ciiPduProtocolsSupported,
       "ciiAdjState": ciiAdjState,
       "ciiErrorOffset": ciiErrorOffset,
       "ciiErrorTLVType": ciiErrorTLVType,
       "ciiNotifManualAddress": ciiNotifManualAddress,
       "ciiNotifIsLevelIndex": ciiNotifIsLevelIndex,
       "ciscoIetfIsisMIBConform": ciscoIetfIsisMIBConform,
       "ciscoIetfIsisMIBGroups": ciscoIetfIsisMIBGroups,
       "ciscoIetfIsisSystemGroup": ciscoIetfIsisSystemGroup,
       "ciscoIetfIsisCircuitGroup": ciscoIetfIsisCircuitGroup,
       "ciscoIetfIsisISAdjGroup": ciscoIetfIsisISAdjGroup,
       "ciscoIetfIsisNotifObjectGroup": ciscoIetfIsisNotifObjectGroup,
       "ciscoIetfIsisNotificationGroup": ciscoIetfIsisNotificationGroup,
       "ciscoIetfIsisISPDUCounterGroup": ciscoIetfIsisISPDUCounterGroup,
       "ciscoIetfIsisRATableGroup": ciscoIetfIsisRATableGroup,
       "ciscoIetfIsisISIPRADestGroup": ciscoIetfIsisISIPRADestGroup,
       "ciscoIetfIsisLSPGroup": ciscoIetfIsisLSPGroup,
       "ciscoIetfIsisMIBCompliances": ciscoIetfIsisMIBCompliances,
       "ciscoIetfIsisMIBCompliance": ciscoIetfIsisMIBCompliance,
       "ciscoIetfIsisMIBAdvCompliance": ciscoIetfIsisMIBAdvCompliance}
)
