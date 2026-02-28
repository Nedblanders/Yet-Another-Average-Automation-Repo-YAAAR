# SNMP MIB module (ISIS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ISIS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:33:06 2026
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

(IndexInteger,
 IndexIntegerNextFree) = mibBuilder.importSymbols(
    "DIFFSERV-MIB",
    "IndexInteger",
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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "mib-2")

(DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

isisMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 138)
)
if mibBuilder.loadTexts:
    isisMIB.setRevisions(
        ("2006-04-04 00:00",)
    )
if mibBuilder.loadTexts:
    isisMIB.setLastUpdated("200604040000Z")
if mibBuilder.loadTexts:
    isisMIB.setOrganization("IETF IS-IS for IP Internets Working Group")
if mibBuilder.loadTexts:
    isisMIB.setContactInfo("IS-IS for IP Internets working Group http://www.ietf.org/html.charters/isis-charter.html isis-wg@ietf.org Jeff Parker Department of Computer Science Middlebury College, Middlebury, Vermont 05753 jeffp at middlbury dot edu")
if mibBuilder.loadTexts:
    isisMIB.setDescription("This document describes a management information base for the IS-IS Routing protocol, as described in ISO 10589, when it is used to construct routing tables for IP networks, as described in RFC 1195. This document is based on a 1994 IETF document by Chris Gunner. This version has been modified to include current syntax, to exclude portions of the protocol that are not relevant to IP, and to add management support for current practice. Copyright (C) The Internet Society (2006). This version of this MIB module is part of RFC 4444; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class IsisOSINSAddress(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )

    if mibBuilder.loadTexts:
        description = "OSI Network Service Address, e.g., NSAP, SNPA, or Network Entity Title"


class IsisSystemID(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(6, 6),
    )
    fixed_length = 6

    if mibBuilder.loadTexts:
        description = "The ID for an Intermediate System. This should be unique within a network, and is included in all PDUs originated by an Intermediate System. The protocol does not place any meanings upon the bits, other than using ordering to break ties in electing a Designated IS on a LAN."
    if mibBuilder.loadTexts:
        reference = "{ISIS.aoi systemId (119)}"


class IsisLinkStatePDUID(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(8, 8),
    )
    fixed_length = 8

    if mibBuilder.loadTexts:
        description = "The 8-byte Link State PDU (LSP) ID, consisting of the 6-byte SystemID of the originating IS; a one-byte PseudoNode ID, which is 0 unless the LSP represents the topology of a LAN; and a one-byte LSP fragment number that is issued in sequence, starting with 0. Non-zero PseudoNode IDs need to be unique to the IS but need not match the IfIndex."
    if mibBuilder.loadTexts:
        reference = "{See section 9.8 of ISO 10589}"


class IsisAdminState(TextualConvention, Integer32):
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
        description = "Type used in enabling and disabling a row."


class IsisLSPBuffSize(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(512, 16000),
    )

    if mibBuilder.loadTexts:
        description = "Integer sub-range for maximum LSP size."


class IsisLevelState(TextualConvention, Integer32):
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


class IsisSupportedProtocol(TextualConvention, Integer32):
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
    if mibBuilder.loadTexts:
        reference = "{See section 5.3.1 of RFC 1195}"


class IsisDefaultMetric(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )

    if mibBuilder.loadTexts:
        description = "Integer sub-range for default metric for single hop. ISO 10589 provides for 4 types of metric. Only the 'default' metric is used in practice."
    if mibBuilder.loadTexts:
        reference = "{See section 7.2.2 of ISO 10589}"


class IsisWideMetric(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )

    if mibBuilder.loadTexts:
        description = "Wide metric for IS Neighbors. ISO 10589 provides a 6-bit metric. Traffic Engineering extensions provide 24-bit metrics."
    if mibBuilder.loadTexts:
        reference = "{See section 3 of RFC 3784}"


class IsisFullMetric(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "Full metric for IP Routes. Traffic Engineering extensions provide 32-bit metrics."
    if mibBuilder.loadTexts:
        reference = "{See section 4 of RFC 3784}"


class IsisMetricType(TextualConvention, Integer32):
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
    if mibBuilder.loadTexts:
        reference = "{See section 7.2.2 of ISO 10589}"


class IsisMetricStyle(TextualConvention, Integer32):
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
        description = "Do we use RFC 1195 style metrics or wide metrics?"
    if mibBuilder.loadTexts:
        reference = "{See section 5 of RFC 3787}"


class IsisISLevel(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("area", 1),
          ("domain", 2))
    )

    if mibBuilder.loadTexts:
        description = "Identifies a level."
    if mibBuilder.loadTexts:
        reference = "{See definitions 3.6.1 and 3.6.11 of ISO 10589}"


class IsisLevel(TextualConvention, Integer32):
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
        *(("level1", 1),
          ("level2", 2),
          ("level1and2", 3))
    )

    if mibBuilder.loadTexts:
        description = "Identifies one or more levels."
    if mibBuilder.loadTexts:
        reference = "{See definitions 3.6.1 and 3.6.11 of ISO 10589}"


class IsisPDUHeader(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )

    if mibBuilder.loadTexts:
        description = "A block to contain the header from a PDU."


class IsisCircuitID(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(7, 7),
    )

    if mibBuilder.loadTexts:
        description = "ID for a circuit."
    if mibBuilder.loadTexts:
        reference = "{See section 7.2.7 of ISO 10589}"


class IsisISPriority(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 127),
    )

    if mibBuilder.loadTexts:
        description = "Integer sub-range for IS-IS priority."
    if mibBuilder.loadTexts:
        reference = "{See section 9.5 of ISO 10589}"


class IsisUnsigned16TC(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "An Unsigned32 further restricted to 16 bits. Note that the ASN.1 BER encoding may still require 24 bits for some values."


class IsisUnsigned8TC(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "An Unsigned32 further restricted to 8 bits. Note that the ASN.1 BER encoding may still require 16 bits for some values."


# MIB Managed Objects in the order of their OIDs

_IsisNotifications_ObjectIdentity = ObjectIdentity
isisNotifications = _IsisNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 0)
)
_IsisObjects_ObjectIdentity = ObjectIdentity
isisObjects = _IsisObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 1)
)
_IsisSystem_ObjectIdentity = ObjectIdentity
isisSystem = _IsisSystem_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 1, 1)
)
_IsisSysObject_ObjectIdentity = ObjectIdentity
isisSysObject = _IsisSysObject_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 1)
)


class _IsisSysVersion_Type(Integer32):
    """Custom type isisSysVersion based on Integer32"""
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


_IsisSysVersion_Type.__name__ = "Integer32"
_IsisSysVersion_Object = MibScalar
isisSysVersion = _IsisSysVersion_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 1, 1),
    _IsisSysVersion_Type()
)
isisSysVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysVersion.setStatus("current")
if mibBuilder.loadTexts:
    isisSysVersion.setReference("{ISIS.aoi version (1)}")
if mibBuilder.loadTexts:
    isisSysVersion.setDescription("The version number of the IS-IS protocol that is implemented.")


class _IsisSysLevelType_Type(IsisLevel):
    """Custom type isisSysLevelType based on IsisLevel"""
    defaultValue = 3


_IsisSysLevelType_Type.__name__ = "IsisLevel"
_IsisSysLevelType_Object = MibScalar
isisSysLevelType = _IsisSysLevelType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 1, 2),
    _IsisSysLevelType_Type()
)
isisSysLevelType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysLevelType.setStatus("current")
if mibBuilder.loadTexts:
    isisSysLevelType.setReference("{ISIS.aoi iSType (2)}")
if mibBuilder.loadTexts:
    isisSysLevelType.setDescription("At which levels is the Intermediate System running? This object may not be modified when the isisSysAdminState variable is in state 'on' for this Intermediate System. Configured values MUST survive an agent reboot.")
_IsisSysID_Type = IsisSystemID
_IsisSysID_Object = MibScalar
isisSysID = _IsisSysID_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 1, 3),
    _IsisSysID_Type()
)
isisSysID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysID.setStatus("current")
if mibBuilder.loadTexts:
    isisSysID.setReference("{ISIS.aoi systemId (119)}")
if mibBuilder.loadTexts:
    isisSysID.setDescription("The ID for this Intermediate System. This value is appended to each of the area addresses to form the Network Entity Titles. The derivation of a value for this object is implementation specific. Some implementations may automatically assign values and not permit an SNMP write, while others may require the value to be set manually. Configured values MUST survive an agent reboot.")


class _IsisSysMaxPathSplits_Type(Unsigned32):
    """Custom type isisSysMaxPathSplits based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_IsisSysMaxPathSplits_Type.__name__ = "Unsigned32"
_IsisSysMaxPathSplits_Object = MibScalar
isisSysMaxPathSplits = _IsisSysMaxPathSplits_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 1, 4),
    _IsisSysMaxPathSplits_Type()
)
isisSysMaxPathSplits.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysMaxPathSplits.setStatus("current")
if mibBuilder.loadTexts:
    isisSysMaxPathSplits.setReference("{ISIS.aoi maximumPathSplits (3)}")
if mibBuilder.loadTexts:
    isisSysMaxPathSplits.setDescription("Maximum number of paths with equal routing metric value which it is permitted to split between. This object may not be modified when the isisSysAdminState variable is in state 'on' for this Intermediate System. Configured values MUST survive an agent reboot.")


class _IsisSysMaxLSPGenInt_Type(Unsigned32):
    """Custom type isisSysMaxLSPGenInt based on Unsigned32"""
    defaultValue = 900

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65235),
    )


_IsisSysMaxLSPGenInt_Type.__name__ = "Unsigned32"
_IsisSysMaxLSPGenInt_Object = MibScalar
isisSysMaxLSPGenInt = _IsisSysMaxLSPGenInt_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 1, 5),
    _IsisSysMaxLSPGenInt_Type()
)
isisSysMaxLSPGenInt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysMaxLSPGenInt.setStatus("current")
if mibBuilder.loadTexts:
    isisSysMaxLSPGenInt.setUnits("seconds")
if mibBuilder.loadTexts:
    isisSysMaxLSPGenInt.setReference("{ISIS.aoi maximumLSPGenerationInterval (6)}")
if mibBuilder.loadTexts:
    isisSysMaxLSPGenInt.setDescription("Maximum interval, in seconds, between generated LSPs by this Intermediate System. This object follows the ResettingTimer behavior. The value must be greater than any value configured for isisSysLevelMinLSPGenInt, and should be at least 300 seconds less than isisSysMaxAge. Configured values MUST survive an agent reboot.")


class _IsisSysPollESHelloRate_Type(IsisUnsigned16TC):
    """Custom type isisSysPollESHelloRate based on IsisUnsigned16TC"""
    defaultValue = 50

    subtypeSpec = IsisUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_IsisSysPollESHelloRate_Type.__name__ = "IsisUnsigned16TC"
_IsisSysPollESHelloRate_Object = MibScalar
isisSysPollESHelloRate = _IsisSysPollESHelloRate_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 1, 6),
    _IsisSysPollESHelloRate_Type()
)
isisSysPollESHelloRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysPollESHelloRate.setStatus("current")
if mibBuilder.loadTexts:
    isisSysPollESHelloRate.setUnits("seconds")
if mibBuilder.loadTexts:
    isisSysPollESHelloRate.setReference("{ISIS.aoi pollESHelloRate (13)}")
if mibBuilder.loadTexts:
    isisSysPollESHelloRate.setDescription("The value, in seconds, to be used for the suggested ES configuration timer in ISH PDUs when soliciting the ES configuration. Configured values MUST survive an agent reboot.")


class _IsisSysWaitTime_Type(IsisUnsigned16TC):
    """Custom type isisSysWaitTime based on IsisUnsigned16TC"""
    defaultValue = 60

    subtypeSpec = IsisUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_IsisSysWaitTime_Type.__name__ = "IsisUnsigned16TC"
_IsisSysWaitTime_Object = MibScalar
isisSysWaitTime = _IsisSysWaitTime_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 1, 7),
    _IsisSysWaitTime_Type()
)
isisSysWaitTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysWaitTime.setStatus("current")
if mibBuilder.loadTexts:
    isisSysWaitTime.setUnits("seconds")
if mibBuilder.loadTexts:
    isisSysWaitTime.setReference("{ISIS.aoi waitingTime (15)}")
if mibBuilder.loadTexts:
    isisSysWaitTime.setDescription("Number of seconds to delay in state 'waiting' before entering the state 'on'. This object follows the ResettingTimer behavior. Configured values MUST survive an agent reboot.")


class _IsisSysAdminState_Type(IsisAdminState):
    """Custom type isisSysAdminState based on IsisAdminState"""
    defaultValue = 2


_IsisSysAdminState_Type.__name__ = "IsisAdminState"
_IsisSysAdminState_Object = MibScalar
isisSysAdminState = _IsisSysAdminState_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 1, 8),
    _IsisSysAdminState_Type()
)
isisSysAdminState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysAdminState.setStatus("current")
if mibBuilder.loadTexts:
    isisSysAdminState.setDescription("The administrative state of this Intermediate System. Setting this object to the value 'on' when its current value is 'off' enables the Intermediate System. Configured values MUST survive an agent reboot.")


class _IsisSysL2toL1Leaking_Type(TruthValue):
    """Custom type isisSysL2toL1Leaking based on TruthValue"""
    defaultValue = 2


_IsisSysL2toL1Leaking_Type.__name__ = "TruthValue"
_IsisSysL2toL1Leaking_Object = MibScalar
isisSysL2toL1Leaking = _IsisSysL2toL1Leaking_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 1, 9),
    _IsisSysL2toL1Leaking_Type()
)
isisSysL2toL1Leaking.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysL2toL1Leaking.setStatus("current")
if mibBuilder.loadTexts:
    isisSysL2toL1Leaking.setDescription("If true, allow the router to leak L2 routes into L1. Configured values MUST survive an agent reboot.")


class _IsisSysMaxAge_Type(IsisUnsigned16TC):
    """Custom type isisSysMaxAge based on IsisUnsigned16TC"""
    defaultValue = 1200

    subtypeSpec = IsisUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(350, 65535),
    )


_IsisSysMaxAge_Type.__name__ = "IsisUnsigned16TC"
_IsisSysMaxAge_Object = MibScalar
isisSysMaxAge = _IsisSysMaxAge_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 1, 10),
    _IsisSysMaxAge_Type()
)
isisSysMaxAge.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysMaxAge.setStatus("current")
if mibBuilder.loadTexts:
    isisSysMaxAge.setUnits("seconds")
if mibBuilder.loadTexts:
    isisSysMaxAge.setDescription("Value to place in RemainingLifeTime field of the LSPs we generate. This should be at least 300 seconds greater than isisSysMaxLSPGenInt. Configured values MUST survive an agent reboot.")


class _IsisSysReceiveLSPBufferSize_Type(IsisUnsigned16TC):
    """Custom type isisSysReceiveLSPBufferSize based on IsisUnsigned16TC"""
    defaultValue = 1492

    subtypeSpec = IsisUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1492, 16000),
    )


_IsisSysReceiveLSPBufferSize_Type.__name__ = "IsisUnsigned16TC"
_IsisSysReceiveLSPBufferSize_Object = MibScalar
isisSysReceiveLSPBufferSize = _IsisSysReceiveLSPBufferSize_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 1, 11),
    _IsisSysReceiveLSPBufferSize_Type()
)
isisSysReceiveLSPBufferSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysReceiveLSPBufferSize.setStatus("current")
if mibBuilder.loadTexts:
    isisSysReceiveLSPBufferSize.setUnits("bytes")
if mibBuilder.loadTexts:
    isisSysReceiveLSPBufferSize.setDescription("Size of the largest buffer we are designed or configured to store. This should be at least as big as the maximum isisSysLevelOrigLSPBuffSize supported by the system. If resources allow, we will store and flood LSPs larger than isisSysReceiveLSPBufferSize, as this can help avoid problems in networks with different values for isisSysLevelOrigLSPBuffSize. Configured values MUST survive an agent reboot.")


class _IsisSysProtSupported_Type(Bits):
    """Custom type isisSysProtSupported based on Bits"""
    namedValues = NamedValues(
        *(("iso8473", 0),
          ("ipv4", 1),
          ("ipv6", 2))
    )

_IsisSysProtSupported_Type.__name__ = "Bits"
_IsisSysProtSupported_Object = MibScalar
isisSysProtSupported = _IsisSysProtSupported_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 1, 12),
    _IsisSysProtSupported_Type()
)
isisSysProtSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysProtSupported.setStatus("current")
if mibBuilder.loadTexts:
    isisSysProtSupported.setDescription("This attribute contains the set of protocols supported by this Intermediate System.")


class _IsisSysNotificationEnable_Type(TruthValue):
    """Custom type isisSysNotificationEnable based on TruthValue"""
    defaultValue = 1


_IsisSysNotificationEnable_Type.__name__ = "TruthValue"
_IsisSysNotificationEnable_Object = MibScalar
isisSysNotificationEnable = _IsisSysNotificationEnable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 1, 13),
    _IsisSysNotificationEnable_Type()
)
isisSysNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    isisSysNotificationEnable.setDescription("If this object is set to true(1), then it enables the emission of IS-IS Notifications. If it is set to false(2), these notifications are not sent. Configured values MUST survive an agent reboot.")
_IsisManAreaAddrTable_Object = MibTable
isisManAreaAddrTable = _IsisManAreaAddrTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 2)
)
if mibBuilder.loadTexts:
    isisManAreaAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    isisManAreaAddrTable.setReference("{ISIS.aoi manualAreaAddresses (10)}")
if mibBuilder.loadTexts:
    isisManAreaAddrTable.setDescription("The set of manual area addresses configured on this Intermediate System. At least one row in which the value of isisManAreaAddrExistState is active must be present. The maximum number of rows in this table for which the object isisManAreaAddrExistState has the value active is 3. An attempt to create more than 3 rows of isisManAreaAddrEntry with state 'active' in one instance of the IS-IS protocol should return inconsistentValue.")
_IsisManAreaAddrEntry_Object = MibTableRow
isisManAreaAddrEntry = _IsisManAreaAddrEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 2, 1)
)
isisManAreaAddrEntry.setIndexNames(
    (0, "ISIS-MIB", "isisManAreaAddr"),
)
if mibBuilder.loadTexts:
    isisManAreaAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisManAreaAddrEntry.setDescription("Each entry contains one area address manually configured on this system. Dynamically created rows MUST survive an agent reboot.")
_IsisManAreaAddr_Type = IsisOSINSAddress
_IsisManAreaAddr_Object = MibTableColumn
isisManAreaAddr = _IsisManAreaAddr_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 2, 1, 1),
    _IsisManAreaAddr_Type()
)
isisManAreaAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisManAreaAddr.setStatus("current")
if mibBuilder.loadTexts:
    isisManAreaAddr.setDescription("A manually configured area address for this system. Note: An index for the entry {1, {49.0001} active} in this table would be the ordered pair (1, (0x03 0x49 0x00 0x01)), as the length of an octet string is part of the OID.")
_IsisManAreaAddrExistState_Type = RowStatus
_IsisManAreaAddrExistState_Object = MibTableColumn
isisManAreaAddrExistState = _IsisManAreaAddrExistState_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 2, 1, 2),
    _IsisManAreaAddrExistState_Type()
)
isisManAreaAddrExistState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisManAreaAddrExistState.setStatus("current")
if mibBuilder.loadTexts:
    isisManAreaAddrExistState.setDescription("The state of the isisManAreaAddrEntry. If the isisSysAdminState for this Intermediate System is 'on' and an attempt is made to set this object to the value 'destroy' or 'notInService' when this is the only isisManAreaAddrEntry in state 'active' for this Intermediate System should return inconsistentValue. A row entry cannot be modified when the value of this object is 'active'.")
_IsisAreaAddrTable_Object = MibTable
isisAreaAddrTable = _IsisAreaAddrTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 3)
)
if mibBuilder.loadTexts:
    isisAreaAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    isisAreaAddrTable.setReference("{ISIS.aoi areaAddresses (18)}")
if mibBuilder.loadTexts:
    isisAreaAddrTable.setDescription("The union of the sets of area addresses reported in all Level 1 LSPs with fragment number zero generated by this Intermediate System, or received from other Intermediate Systems that are reachable via Level 1 routing.")
_IsisAreaAddrEntry_Object = MibTableRow
isisAreaAddrEntry = _IsisAreaAddrEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 3, 1)
)
isisAreaAddrEntry.setIndexNames(
    (0, "ISIS-MIB", "isisAreaAddr"),
)
if mibBuilder.loadTexts:
    isisAreaAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisAreaAddrEntry.setDescription("Each entry contains one area address reported in a Level 1 LSP generated or received by this Intermediate System. Dynamically learned rows do not survive an agent reboot.")
_IsisAreaAddr_Type = IsisOSINSAddress
_IsisAreaAddr_Object = MibTableColumn
isisAreaAddr = _IsisAreaAddr_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 3, 1, 1),
    _IsisAreaAddr_Type()
)
isisAreaAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisAreaAddr.setStatus("current")
if mibBuilder.loadTexts:
    isisAreaAddr.setDescription("An area address reported in a Level 1 LSP.")
_IsisSummAddrTable_Object = MibTable
isisSummAddrTable = _IsisSummAddrTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 4)
)
if mibBuilder.loadTexts:
    isisSummAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    isisSummAddrTable.setDescription("The set of IP summary addresses to use in forming summary TLVs originated by this Intermediate System. An administrator may use a summary address to combine and modify IP Reachability announcements. If the Intermediate system can reach any subset of the summary address, the summary address MUST be announced instead, at the configured metric.")
_IsisSummAddrEntry_Object = MibTableRow
isisSummAddrEntry = _IsisSummAddrEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 4, 1)
)
isisSummAddrEntry.setIndexNames(
    (0, "ISIS-MIB", "isisSummAddressType"),
    (0, "ISIS-MIB", "isisSummAddress"),
    (0, "ISIS-MIB", "isisSummAddrPrefixLen"),
)
if mibBuilder.loadTexts:
    isisSummAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisSummAddrEntry.setDescription("Each entry contains one IP summary address. Dynamically created rows MUST survive an agent reboot. Implementers need to be aware that if the total number of elements (octets or sub-identifiers) in isisSummAddress and isisSummAddrPrefixLen is too great, then OIDs of column instances in this table will have more than 128 subidentifiers and cannot be accessed using SNMPv1, SNMPv2c, or SNMPv3.")
_IsisSummAddressType_Type = InetAddressType
_IsisSummAddressType_Object = MibTableColumn
isisSummAddressType = _IsisSummAddressType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 4, 1, 1),
    _IsisSummAddressType_Type()
)
isisSummAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisSummAddressType.setStatus("current")
if mibBuilder.loadTexts:
    isisSummAddressType.setDescription("The Type of IP address for this summary address.")
_IsisSummAddress_Type = InetAddress
_IsisSummAddress_Object = MibTableColumn
isisSummAddress = _IsisSummAddress_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 4, 1, 2),
    _IsisSummAddress_Type()
)
isisSummAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisSummAddress.setStatus("current")
if mibBuilder.loadTexts:
    isisSummAddress.setDescription("The IP Address value for this summary address. The address must not contain any set host bits (bits set after the address prefix determined by isisSummAddrPrefixLen). The type of this address is determined by the value of the isisSummAddressType object.")
_IsisSummAddrPrefixLen_Type = InetAddressPrefixLength
_IsisSummAddrPrefixLen_Object = MibTableColumn
isisSummAddrPrefixLen = _IsisSummAddrPrefixLen_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 4, 1, 3),
    _IsisSummAddrPrefixLen_Type()
)
isisSummAddrPrefixLen.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisSummAddrPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    isisSummAddrPrefixLen.setDescription("The Length of the IP NetMask for this summary address. The values for the index objects isisSummAddress and isisSummAddrPrefixLen must be consistent. When the value of isisSummAddress (excluding the zone index, if one is present) is x, then the bitwise logical-AND of x with the value of the mask formed from the corresponding index object isisSummAddrPrefixLen MUST be equal to x. If not, then the index pair is not consistent, and an inconsistentName error must be returned on SET or CREATE requests.")
_IsisSummAddrExistState_Type = RowStatus
_IsisSummAddrExistState_Object = MibTableColumn
isisSummAddrExistState = _IsisSummAddrExistState_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 4, 1, 4),
    _IsisSummAddrExistState_Type()
)
isisSummAddrExistState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisSummAddrExistState.setStatus("current")
if mibBuilder.loadTexts:
    isisSummAddrExistState.setDescription("The existence state of this summary address. Support for 'createAndWait' and 'notInService' is not required. A row entry cannot be modified when the value of this object is 'active'.")


class _IsisSummAddrMetric_Type(IsisDefaultMetric):
    """Custom type isisSummAddrMetric based on IsisDefaultMetric"""
    defaultValue = 20


_IsisSummAddrMetric_Type.__name__ = "IsisDefaultMetric"
_IsisSummAddrMetric_Object = MibTableColumn
isisSummAddrMetric = _IsisSummAddrMetric_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 4, 1, 5),
    _IsisSummAddrMetric_Type()
)
isisSummAddrMetric.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisSummAddrMetric.setStatus("current")
if mibBuilder.loadTexts:
    isisSummAddrMetric.setDescription("The metric value to announce this summary address within LSPs generated by this system.")


class _IsisSummAddrFullMetric_Type(IsisFullMetric):
    """Custom type isisSummAddrFullMetric based on IsisFullMetric"""
    defaultValue = 20


_IsisSummAddrFullMetric_Type.__name__ = "IsisFullMetric"
_IsisSummAddrFullMetric_Object = MibTableColumn
isisSummAddrFullMetric = _IsisSummAddrFullMetric_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 4, 1, 6),
    _IsisSummAddrFullMetric_Type()
)
isisSummAddrFullMetric.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisSummAddrFullMetric.setStatus("current")
if mibBuilder.loadTexts:
    isisSummAddrFullMetric.setDescription("The wide metric value to announce this summary address within LSPs generated by this system.")
_IsisRedistributeAddrTable_Object = MibTable
isisRedistributeAddrTable = _IsisRedistributeAddrTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 5)
)
if mibBuilder.loadTexts:
    isisRedistributeAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    isisRedistributeAddrTable.setDescription("This table provides criteria to decide if a route should be leaked from L2 to L1 when Domain Wide Prefix leaking is enabled. Addresses that match the summary mask in the table MUST be announced at L1 by routers when isisSysL2toL1Leaking is enabled. Routes that fall into the ranges specified are announced as is, without being summarized. Routes that do not match a summary mask are not announced.")
_IsisRedistributeAddrEntry_Object = MibTableRow
isisRedistributeAddrEntry = _IsisRedistributeAddrEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 5, 1)
)
isisRedistributeAddrEntry.setIndexNames(
    (0, "ISIS-MIB", "isisRedistributeAddrType"),
    (0, "ISIS-MIB", "isisRedistributeAddrAddress"),
    (0, "ISIS-MIB", "isisRedistributeAddrPrefixLen"),
)
if mibBuilder.loadTexts:
    isisRedistributeAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisRedistributeAddrEntry.setDescription("Each entry contains one configured IP summary address to manage leaking L2 addresses into L1. Dynamically created rows MUST survive an agent reboot. Implementers need to be aware that if the total number of elements (octets or sub-identifiers) in isisRedistributeAddrAddress and isisRedistributeAddrPrefixLen is too great, then OIDs of column instances in this table will have more than 128 subidentifiers and cannot be accessed using SNMPv1, SNMPv2c, or SNMPv3.")
_IsisRedistributeAddrType_Type = InetAddressType
_IsisRedistributeAddrType_Object = MibTableColumn
isisRedistributeAddrType = _IsisRedistributeAddrType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 5, 1, 1),
    _IsisRedistributeAddrType_Type()
)
isisRedistributeAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisRedistributeAddrType.setStatus("current")
if mibBuilder.loadTexts:
    isisRedistributeAddrType.setDescription("The Type of IP address for this summary address.")
_IsisRedistributeAddrAddress_Type = InetAddress
_IsisRedistributeAddrAddress_Object = MibTableColumn
isisRedistributeAddrAddress = _IsisRedistributeAddrAddress_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 5, 1, 2),
    _IsisRedistributeAddrAddress_Type()
)
isisRedistributeAddrAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisRedistributeAddrAddress.setStatus("current")
if mibBuilder.loadTexts:
    isisRedistributeAddrAddress.setDescription("The IP Address value for this summary address. The type of this address is determined by the value of the isisRedistributeAddrType object. The address must not contain any set host bits - bits set after the address prefix determined by isisRedistributeAddrPrefixLen.")
_IsisRedistributeAddrPrefixLen_Type = InetAddressPrefixLength
_IsisRedistributeAddrPrefixLen_Object = MibTableColumn
isisRedistributeAddrPrefixLen = _IsisRedistributeAddrPrefixLen_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 5, 1, 3),
    _IsisRedistributeAddrPrefixLen_Type()
)
isisRedistributeAddrPrefixLen.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisRedistributeAddrPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    isisRedistributeAddrPrefixLen.setDescription("The Length of the IP NetMask for this summary address. The values for the index objects isisRedistributeAddrAddress and isisRedistributeAddrPrefixLen must be consistent. When the value of isisRedistributeAddrAddress (excluding the zone index, if one is present) is x, then the bitwise logical-AND of x with the value of the mask formed from the corresponding index object isisRedistributeAddrPrefixLen MUST be equal to x. If not, then the index pair is not consistent, and an inconsistentName error must be returned on SET or CREATE requests.")
_IsisRedistributeAddrExistState_Type = RowStatus
_IsisRedistributeAddrExistState_Object = MibTableColumn
isisRedistributeAddrExistState = _IsisRedistributeAddrExistState_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 5, 1, 4),
    _IsisRedistributeAddrExistState_Type()
)
isisRedistributeAddrExistState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisRedistributeAddrExistState.setStatus("current")
if mibBuilder.loadTexts:
    isisRedistributeAddrExistState.setDescription("The existence state of this summary address. Support for createAndWait and notInService is not required. A row entry cannot be modified when the value of this object is 'active'.")
_IsisRouterTable_Object = MibTable
isisRouterTable = _IsisRouterTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 6)
)
if mibBuilder.loadTexts:
    isisRouterTable.setStatus("current")
if mibBuilder.loadTexts:
    isisRouterTable.setDescription("The set of hostnames and router ID.")
_IsisRouterEntry_Object = MibTableRow
isisRouterEntry = _IsisRouterEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 6, 1)
)
isisRouterEntry.setIndexNames(
    (0, "ISIS-MIB", "isisRouterSysID"),
    (0, "ISIS-MIB", "isisRouterLevel"),
)
if mibBuilder.loadTexts:
    isisRouterEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisRouterEntry.setDescription("Each entry tracks information about one Intermediate System at one level. Dynamically learned rows do not survive an agent reboot.")
_IsisRouterSysID_Type = IsisSystemID
_IsisRouterSysID_Object = MibTableColumn
isisRouterSysID = _IsisRouterSysID_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 6, 1, 1),
    _IsisRouterSysID_Type()
)
isisRouterSysID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisRouterSysID.setStatus("current")
if mibBuilder.loadTexts:
    isisRouterSysID.setDescription("The System ID of the Intermediate System.")
_IsisRouterLevel_Type = IsisISLevel
_IsisRouterLevel_Object = MibTableColumn
isisRouterLevel = _IsisRouterLevel_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 6, 1, 2),
    _IsisRouterLevel_Type()
)
isisRouterLevel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisRouterLevel.setStatus("current")
if mibBuilder.loadTexts:
    isisRouterLevel.setDescription("The level at which the information about this Intermediate System was received.")
_IsisRouterHostName_Type = SnmpAdminString
_IsisRouterHostName_Object = MibTableColumn
isisRouterHostName = _IsisRouterHostName_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 6, 1, 3),
    _IsisRouterHostName_Type()
)
isisRouterHostName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisRouterHostName.setStatus("current")
if mibBuilder.loadTexts:
    isisRouterHostName.setDescription("The hostname listed in the LSP, or a zero-length string if none.")
_IsisRouterID_Type = Unsigned32
_IsisRouterID_Object = MibTableColumn
isisRouterID = _IsisRouterID_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 1, 6, 1, 4),
    _IsisRouterID_Type()
)
isisRouterID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisRouterID.setStatus("current")
if mibBuilder.loadTexts:
    isisRouterID.setDescription("The Router ID found in the LSP, or zero if none.")
_IsisSysLevel_ObjectIdentity = ObjectIdentity
isisSysLevel = _IsisSysLevel_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 1, 2)
)
_IsisSysLevelTable_Object = MibTable
isisSysLevelTable = _IsisSysLevelTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 2, 1)
)
if mibBuilder.loadTexts:
    isisSysLevelTable.setStatus("current")
if mibBuilder.loadTexts:
    isisSysLevelTable.setDescription("Level specific information about the System.")
_IsisSysLevelEntry_Object = MibTableRow
isisSysLevelEntry = _IsisSysLevelEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 2, 1, 1)
)
isisSysLevelEntry.setIndexNames(
    (0, "ISIS-MIB", "isisSysLevelIndex"),
)
if mibBuilder.loadTexts:
    isisSysLevelEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisSysLevelEntry.setDescription("Each row describes variables configured for Area or Domain. Configured values MUST survive an agent reboot.")
_IsisSysLevelIndex_Type = IsisISLevel
_IsisSysLevelIndex_Object = MibTableColumn
isisSysLevelIndex = _IsisSysLevelIndex_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 2, 1, 1, 1),
    _IsisSysLevelIndex_Type()
)
isisSysLevelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisSysLevelIndex.setStatus("current")
if mibBuilder.loadTexts:
    isisSysLevelIndex.setDescription("The level that this entry describes.")


class _IsisSysLevelOrigLSPBuffSize_Type(IsisLSPBuffSize):
    """Custom type isisSysLevelOrigLSPBuffSize based on IsisLSPBuffSize"""
    defaultValue = 1492


_IsisSysLevelOrigLSPBuffSize_Type.__name__ = "IsisLSPBuffSize"
_IsisSysLevelOrigLSPBuffSize_Object = MibTableColumn
isisSysLevelOrigLSPBuffSize = _IsisSysLevelOrigLSPBuffSize_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 2, 1, 1, 2),
    _IsisSysLevelOrigLSPBuffSize_Type()
)
isisSysLevelOrigLSPBuffSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysLevelOrigLSPBuffSize.setStatus("current")
if mibBuilder.loadTexts:
    isisSysLevelOrigLSPBuffSize.setReference("{ISIS.aoi originatingL1LSPBufferSize (9)}")
if mibBuilder.loadTexts:
    isisSysLevelOrigLSPBuffSize.setDescription("The maximum size of LSPs and SNPs originated by this Intermediate System at this level. This object may not be modified when the isisSysAdminState variable is in state 'on' for this Intermediate System.")


class _IsisSysLevelMinLSPGenInt_Type(IsisUnsigned16TC):
    """Custom type isisSysLevelMinLSPGenInt based on IsisUnsigned16TC"""
    defaultValue = 30

    subtypeSpec = IsisUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_IsisSysLevelMinLSPGenInt_Type.__name__ = "IsisUnsigned16TC"
_IsisSysLevelMinLSPGenInt_Object = MibTableColumn
isisSysLevelMinLSPGenInt = _IsisSysLevelMinLSPGenInt_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 2, 1, 1, 3),
    _IsisSysLevelMinLSPGenInt_Type()
)
isisSysLevelMinLSPGenInt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysLevelMinLSPGenInt.setStatus("current")
if mibBuilder.loadTexts:
    isisSysLevelMinLSPGenInt.setUnits("seconds")
if mibBuilder.loadTexts:
    isisSysLevelMinLSPGenInt.setReference("{ISIS.aoi minimumLSPGenerationInterval (11)}")
if mibBuilder.loadTexts:
    isisSysLevelMinLSPGenInt.setDescription("Minimum interval, in seconds, between successive generation of LSPs with the same LSPID at this level by this Intermediate System.")
_IsisSysLevelState_Type = IsisLevelState
_IsisSysLevelState_Object = MibTableColumn
isisSysLevelState = _IsisSysLevelState_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 2, 1, 1, 4),
    _IsisSysLevelState_Type()
)
isisSysLevelState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysLevelState.setStatus("current")
if mibBuilder.loadTexts:
    isisSysLevelState.setReference("{ISIS.aoi l1State (17)}")
if mibBuilder.loadTexts:
    isisSysLevelState.setDescription("The state of the database at this level. The value 'off' indicates that IS-IS is not active at this level. The value 'on' indicates that IS-IS is active at this level and is not overloaded. The value 'waiting' indicates a database that is low on an essential resource, such as memory. The administrator may force the state to 'overloaded' by setting the object isisSysLevelSetOverload. If the state is 'waiting' or 'overloaded', we originate LSPs with the overload bit set.")


class _IsisSysLevelSetOverload_Type(TruthValue):
    """Custom type isisSysLevelSetOverload based on TruthValue"""
    defaultValue = 2


_IsisSysLevelSetOverload_Type.__name__ = "TruthValue"
_IsisSysLevelSetOverload_Object = MibTableColumn
isisSysLevelSetOverload = _IsisSysLevelSetOverload_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 2, 1, 1, 5),
    _IsisSysLevelSetOverload_Type()
)
isisSysLevelSetOverload.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysLevelSetOverload.setStatus("current")
if mibBuilder.loadTexts:
    isisSysLevelSetOverload.setDescription("Administratively set the overload bit for the level. The overload bit MUST continue to be set if the implementation runs out of memory, independent of this variable. It may also be set manually independent of this variable, using the isisSysLevelSetOverloadUntil object.")
_IsisSysLevelSetOverloadUntil_Type = Unsigned32
_IsisSysLevelSetOverloadUntil_Object = MibTableColumn
isisSysLevelSetOverloadUntil = _IsisSysLevelSetOverloadUntil_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 2, 1, 1, 6),
    _IsisSysLevelSetOverloadUntil_Type()
)
isisSysLevelSetOverloadUntil.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysLevelSetOverloadUntil.setStatus("current")
if mibBuilder.loadTexts:
    isisSysLevelSetOverloadUntil.setUnits("Seconds until clearing manually set Overload Bit")
if mibBuilder.loadTexts:
    isisSysLevelSetOverloadUntil.setDescription("If this object is non-zero, the overload bit is set at this level when the isisSysAdminState variable goes to state 'on' for this Intermediate System. The overload bit remains set for isisSysLevelSetOverloadUntil seconds. When isisSysLevelSetOverloadUntil seconds have elapsed, the overload flag remains set if the implementation has run out of memory, or if it is set manually using the isisSysLevelSetOverload object. If isisSysLevelSetOverload is false, the system clears the overload bit when isisSysLevelSetOverloadUntil seconds have elapsed, if the system has not run out of memory.")


class _IsisSysLevelMetricStyle_Type(IsisMetricStyle):
    """Custom type isisSysLevelMetricStyle based on IsisMetricStyle"""
    defaultValue = 1


_IsisSysLevelMetricStyle_Type.__name__ = "IsisMetricStyle"
_IsisSysLevelMetricStyle_Object = MibTableColumn
isisSysLevelMetricStyle = _IsisSysLevelMetricStyle_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 2, 1, 1, 7),
    _IsisSysLevelMetricStyle_Type()
)
isisSysLevelMetricStyle.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysLevelMetricStyle.setStatus("current")
if mibBuilder.loadTexts:
    isisSysLevelMetricStyle.setDescription("Which style of metric do we generate in our LSPs at this level?")


class _IsisSysLevelSPFConsiders_Type(IsisMetricStyle):
    """Custom type isisSysLevelSPFConsiders based on IsisMetricStyle"""
    defaultValue = 1


_IsisSysLevelSPFConsiders_Type.__name__ = "IsisMetricStyle"
_IsisSysLevelSPFConsiders_Object = MibTableColumn
isisSysLevelSPFConsiders = _IsisSysLevelSPFConsiders_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 2, 1, 1, 8),
    _IsisSysLevelSPFConsiders_Type()
)
isisSysLevelSPFConsiders.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysLevelSPFConsiders.setStatus("current")
if mibBuilder.loadTexts:
    isisSysLevelSPFConsiders.setDescription("Which style of metric do we consider in our SPF computation at this level?")


class _IsisSysLevelTEEnabled_Type(TruthValue):
    """Custom type isisSysLevelTEEnabled based on TruthValue"""
    defaultValue = 2


_IsisSysLevelTEEnabled_Type.__name__ = "TruthValue"
_IsisSysLevelTEEnabled_Object = MibTableColumn
isisSysLevelTEEnabled = _IsisSysLevelTEEnabled_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 2, 1, 1, 9),
    _IsisSysLevelTEEnabled_Type()
)
isisSysLevelTEEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisSysLevelTEEnabled.setStatus("current")
if mibBuilder.loadTexts:
    isisSysLevelTEEnabled.setDescription("Do we do Traffic Engineering at this level?")
_IsisCirc_ObjectIdentity = ObjectIdentity
isisCirc = _IsisCirc_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 1, 3)
)
_IsisNextCircIndex_Type = IndexIntegerNextFree
_IsisNextCircIndex_Object = MibScalar
isisNextCircIndex = _IsisNextCircIndex_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 1),
    _IsisNextCircIndex_Type()
)
isisNextCircIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisNextCircIndex.setStatus("current")
if mibBuilder.loadTexts:
    isisNextCircIndex.setDescription("This object is used to assist a management application in creating new rows in the isisCircTable. If it is possible to create a new instance of isisCircEntry, then this object will contain a non-zero value that is not in use as the index of any row in the isisCircTable. The network manager reads the value of this object and then (if the value read is non-zero) attempts to create the corresponding instance of isisCircEntry. If the set request fails with the code 'inconsistentValue', then the process must be repeated; if the set request succeeds, then the agent will change the value of this object according to an implementation-specific algorithm.")
_IsisCircTable_Object = MibTable
isisCircTable = _IsisCircTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2)
)
if mibBuilder.loadTexts:
    isisCircTable.setStatus("current")
if mibBuilder.loadTexts:
    isisCircTable.setDescription("The table of circuits used by this Intermediate System.")
_IsisCircEntry_Object = MibTableRow
isisCircEntry = _IsisCircEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1)
)
isisCircEntry.setIndexNames(
    (0, "ISIS-MIB", "isisCircIndex"),
)
if mibBuilder.loadTexts:
    isisCircEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisCircEntry.setDescription("An isisCircEntry exists for each circuit configured for Integrated IS-IS on this system. Dynamically created rows MUST survive an agent reboot.")
_IsisCircIndex_Type = IndexInteger
_IsisCircIndex_Object = MibTableColumn
isisCircIndex = _IsisCircIndex_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1, 1),
    _IsisCircIndex_Type()
)
isisCircIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisCircIndex.setStatus("current")
if mibBuilder.loadTexts:
    isisCircIndex.setDescription("An index used to uniquely identify this circuit. When creating a row in this table, the isisNextCircIndex object should be retrieved, and its value should be specified as the value of this index using a SET operation. A retrieved value of zero(0) indicates that no rows can be created at this time.")
_IsisCircIfIndex_Type = InterfaceIndex
_IsisCircIfIndex_Object = MibTableColumn
isisCircIfIndex = _IsisCircIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1, 2),
    _IsisCircIfIndex_Type()
)
isisCircIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisCircIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    isisCircIfIndex.setDescription("The value of ifIndex for the interface to which this circuit corresponds. This object cannot be modified after creation.")


class _IsisCircAdminState_Type(IsisAdminState):
    """Custom type isisCircAdminState based on IsisAdminState"""
    defaultValue = 2


_IsisCircAdminState_Type.__name__ = "IsisAdminState"
_IsisCircAdminState_Object = MibTableColumn
isisCircAdminState = _IsisCircAdminState_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1, 3),
    _IsisCircAdminState_Type()
)
isisCircAdminState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisCircAdminState.setStatus("current")
if mibBuilder.loadTexts:
    isisCircAdminState.setDescription("The administrative state of the circuit.")
_IsisCircExistState_Type = RowStatus
_IsisCircExistState_Object = MibTableColumn
isisCircExistState = _IsisCircExistState_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1, 4),
    _IsisCircExistState_Type()
)
isisCircExistState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisCircExistState.setStatus("current")
if mibBuilder.loadTexts:
    isisCircExistState.setDescription("The existence state of this circuit. Setting the state to 'notInService' halts the generation and processing of IS-IS protocol PDUs on this circuit. Setting the state to destroy will also erase any configuration associated with the circuit. Support for 'createAndWait' and 'notInService' is not required. A row entry cannot be modified when the value of this object is 'active'.")


class _IsisCircType_Type(Integer32):
    """Custom type isisCircType based on Integer32"""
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


_IsisCircType_Type.__name__ = "Integer32"
_IsisCircType_Object = MibTableColumn
isisCircType = _IsisCircType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1, 5),
    _IsisCircType_Type()
)
isisCircType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisCircType.setStatus("current")
if mibBuilder.loadTexts:
    isisCircType.setReference("{ISIS.aoi type (33)}")
if mibBuilder.loadTexts:
    isisCircType.setDescription("The type of the circuit. This object follows the ReplaceOnlyWhileDisabled behavior. The type specified must be compatible with the type of the interface defined by the value of isisCircIfIndex.")


class _IsisCircExtDomain_Type(TruthValue):
    """Custom type isisCircExtDomain based on TruthValue"""
    defaultValue = 2


_IsisCircExtDomain_Type.__name__ = "TruthValue"
_IsisCircExtDomain_Object = MibTableColumn
isisCircExtDomain = _IsisCircExtDomain_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1, 6),
    _IsisCircExtDomain_Type()
)
isisCircExtDomain.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisCircExtDomain.setStatus("current")
if mibBuilder.loadTexts:
    isisCircExtDomain.setReference("{ISIS.aoi externalDomain (46)}")
if mibBuilder.loadTexts:
    isisCircExtDomain.setDescription("If true, suppress normal transmission of and interpretation of Intra-domain IS-IS PDUs on this circuit.")


class _IsisCircLevelType_Type(IsisLevel):
    """Custom type isisCircLevelType based on IsisLevel"""
    defaultValue = 3


_IsisCircLevelType_Type.__name__ = "IsisLevel"
_IsisCircLevelType_Object = MibTableColumn
isisCircLevelType = _IsisCircLevelType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1, 7),
    _IsisCircLevelType_Type()
)
isisCircLevelType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisCircLevelType.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelType.setDescription("Indicates which type of packets will be sent and accepted on this circuit. The values set will be saved, but the values used will be modified by the settings of isisSysLevelType. Thus, if the isisSysTpe is level2 and the isisCircLevelType for a circuit is level1, the circuit will not send or receive IS-IS packets. This object follows the ReplaceOnlyWhileDisabled behavior.")


class _IsisCircPassiveCircuit_Type(TruthValue):
    """Custom type isisCircPassiveCircuit based on TruthValue"""
    defaultValue = 2


_IsisCircPassiveCircuit_Type.__name__ = "TruthValue"
_IsisCircPassiveCircuit_Object = MibTableColumn
isisCircPassiveCircuit = _IsisCircPassiveCircuit_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1, 8),
    _IsisCircPassiveCircuit_Type()
)
isisCircPassiveCircuit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisCircPassiveCircuit.setStatus("current")
if mibBuilder.loadTexts:
    isisCircPassiveCircuit.setDescription("Should we include this interface in LSPs, even if it is not running the IS-IS Protocol?")


class _IsisCircMeshGroupEnabled_Type(Integer32):
    """Custom type isisCircMeshGroupEnabled based on Integer32"""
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


_IsisCircMeshGroupEnabled_Type.__name__ = "Integer32"
_IsisCircMeshGroupEnabled_Object = MibTableColumn
isisCircMeshGroupEnabled = _IsisCircMeshGroupEnabled_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1, 9),
    _IsisCircMeshGroupEnabled_Type()
)
isisCircMeshGroupEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisCircMeshGroupEnabled.setStatus("current")
if mibBuilder.loadTexts:
    isisCircMeshGroupEnabled.setReference("{ RFC 2973 }")
if mibBuilder.loadTexts:
    isisCircMeshGroupEnabled.setDescription("Is this port a member of a mesh group, or is it blocked? Circuits in the same mesh group act as a virtual multiaccess network. LSPs seen on one circuit in a mesh group will not be flooded to another circuit in the same mesh group.")
_IsisCircMeshGroup_Type = Unsigned32
_IsisCircMeshGroup_Object = MibTableColumn
isisCircMeshGroup = _IsisCircMeshGroup_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1, 10),
    _IsisCircMeshGroup_Type()
)
isisCircMeshGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisCircMeshGroup.setStatus("current")
if mibBuilder.loadTexts:
    isisCircMeshGroup.setReference("{ RFC 2973 }")
if mibBuilder.loadTexts:
    isisCircMeshGroup.setDescription("Circuits in the same mesh group act as a virtual multiaccess network. LSPs seen on one circuit in a mesh group will not be flooded to another circuit in the same mesh group. If isisCircMeshGroupEnabled is inactive or blocked, this value is ignored.")


class _IsisCircSmallHellos_Type(TruthValue):
    """Custom type isisCircSmallHellos based on TruthValue"""
    defaultValue = 2


_IsisCircSmallHellos_Type.__name__ = "TruthValue"
_IsisCircSmallHellos_Object = MibTableColumn
isisCircSmallHellos = _IsisCircSmallHellos_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1, 11),
    _IsisCircSmallHellos_Type()
)
isisCircSmallHellos.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisCircSmallHellos.setStatus("current")
if mibBuilder.loadTexts:
    isisCircSmallHellos.setDescription("Can we send unpadded hellos on LAN circuits? False means the LAN Hellos must be padded. Implementations should allow the administrator to read this value. An implementation need not be able to support unpadded hellos to be conformant.")
_IsisCircLastUpTime_Type = TimeStamp
_IsisCircLastUpTime_Object = MibTableColumn
isisCircLastUpTime = _IsisCircLastUpTime_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1, 12),
    _IsisCircLastUpTime_Type()
)
isisCircLastUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisCircLastUpTime.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLastUpTime.setDescription("How long the circuit has been enabled, measured in hundredths of seconds since the last re-initialization of the network management subsystem; 0 if the circuit has never been 'on'.")


class _IsisCirc3WayEnabled_Type(TruthValue):
    """Custom type isisCirc3WayEnabled based on TruthValue"""
    defaultValue = 1


_IsisCirc3WayEnabled_Type.__name__ = "TruthValue"
_IsisCirc3WayEnabled_Object = MibTableColumn
isisCirc3WayEnabled = _IsisCirc3WayEnabled_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1, 13),
    _IsisCirc3WayEnabled_Type()
)
isisCirc3WayEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisCirc3WayEnabled.setStatus("current")
if mibBuilder.loadTexts:
    isisCirc3WayEnabled.setDescription("Is this circuit enabled to run 3Way handshake?")
_IsisCircExtendedCircID_Type = Unsigned32
_IsisCircExtendedCircID_Object = MibTableColumn
isisCircExtendedCircID = _IsisCircExtendedCircID_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 3, 2, 1, 14),
    _IsisCircExtendedCircID_Type()
)
isisCircExtendedCircID.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisCircExtendedCircID.setStatus("current")
if mibBuilder.loadTexts:
    isisCircExtendedCircID.setDescription("The value to be used as the extended circuit ID in 3Way handshake. This value is only used if isisCirc3WayEnabled is true, and it must be unique across all circuits on this IS.")
_IsisCircLevelValues_ObjectIdentity = ObjectIdentity
isisCircLevelValues = _IsisCircLevelValues_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 1, 4)
)
_IsisCircLevelTable_Object = MibTable
isisCircLevelTable = _IsisCircLevelTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1)
)
if mibBuilder.loadTexts:
    isisCircLevelTable.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelTable.setDescription("Level specific information about circuits used by IS-IS.")
_IsisCircLevelEntry_Object = MibTableRow
isisCircLevelEntry = _IsisCircLevelEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1)
)
isisCircLevelEntry.setIndexNames(
    (0, "ISIS-MIB", "isisCircIndex"),
    (0, "ISIS-MIB", "isisCircLevelIndex"),
)
if mibBuilder.loadTexts:
    isisCircLevelEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelEntry.setDescription("An isisCircLevelEntry exists for each level on each circuit configured for Integrated IS-IS on this system. Configured values MUST survive an agent reboot.")
_IsisCircLevelIndex_Type = IsisISLevel
_IsisCircLevelIndex_Object = MibTableColumn
isisCircLevelIndex = _IsisCircLevelIndex_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1, 1),
    _IsisCircLevelIndex_Type()
)
isisCircLevelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisCircLevelIndex.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelIndex.setDescription("The level that this entry describes.")


class _IsisCircLevelMetric_Type(IsisDefaultMetric):
    """Custom type isisCircLevelMetric based on IsisDefaultMetric"""
    defaultValue = 10


_IsisCircLevelMetric_Type.__name__ = "IsisDefaultMetric"
_IsisCircLevelMetric_Object = MibTableColumn
isisCircLevelMetric = _IsisCircLevelMetric_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1, 2),
    _IsisCircLevelMetric_Type()
)
isisCircLevelMetric.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisCircLevelMetric.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelMetric.setReference("{ISIS.aoi l1DefaultMetric (35)}")
if mibBuilder.loadTexts:
    isisCircLevelMetric.setDescription("The metric value of this circuit for this level.")


class _IsisCircLevelWideMetric_Type(IsisWideMetric):
    """Custom type isisCircLevelWideMetric based on IsisWideMetric"""
    defaultValue = 10


_IsisCircLevelWideMetric_Type.__name__ = "IsisWideMetric"
_IsisCircLevelWideMetric_Object = MibTableColumn
isisCircLevelWideMetric = _IsisCircLevelWideMetric_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1, 3),
    _IsisCircLevelWideMetric_Type()
)
isisCircLevelWideMetric.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisCircLevelWideMetric.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelWideMetric.setDescription("The wide metric value of this circuit for this level.")


class _IsisCircLevelISPriority_Type(IsisISPriority):
    """Custom type isisCircLevelISPriority based on IsisISPriority"""
    defaultValue = 64


_IsisCircLevelISPriority_Type.__name__ = "IsisISPriority"
_IsisCircLevelISPriority_Object = MibTableColumn
isisCircLevelISPriority = _IsisCircLevelISPriority_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1, 4),
    _IsisCircLevelISPriority_Type()
)
isisCircLevelISPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisCircLevelISPriority.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelISPriority.setReference("{ISIS.aoi l2IntermediateSystemPriority (73)}")
if mibBuilder.loadTexts:
    isisCircLevelISPriority.setDescription("The priority for becoming the LAN-Designated Intermediate System at this level.")


class _IsisCircLevelIDOctet_Type(Unsigned32):
    """Custom type isisCircLevelIDOctet based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_IsisCircLevelIDOctet_Type.__name__ = "Unsigned32"
_IsisCircLevelIDOctet_Object = MibTableColumn
isisCircLevelIDOctet = _IsisCircLevelIDOctet_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1, 5),
    _IsisCircLevelIDOctet_Type()
)
isisCircLevelIDOctet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisCircLevelIDOctet.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelIDOctet.setDescription("A one-byte identifier for the circuit selected by the Intermediate System. On point-to-point circuits, the value is used as the Local Circuit ID in point-to-point IIH PDUs transmitted on this circuit. In this case, values of isisCircLevelIDOctet do not need to be unique. For broadcast circuits, the value is used to generate the LAN ID that will be used if this Intermediate System is elected as the Designated IS on this circuit. The value is required to differ on LANs where the Intermediate System is the Designated Intermediate System.")
_IsisCircLevelID_Type = IsisCircuitID
_IsisCircLevelID_Object = MibTableColumn
isisCircLevelID = _IsisCircLevelID_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1, 6),
    _IsisCircLevelID_Type()
)
isisCircLevelID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisCircLevelID.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelID.setReference("{ISIS.aoi ptPtCircuitID (51)}")
if mibBuilder.loadTexts:
    isisCircLevelID.setDescription("On a point-to-point circuit with a fully initialized adjacency to a peer IS, the value of this object is the circuit ID negotiated during adjacency initialization. On a point to point circuit without such an adjacency, the value is the concatenation of the local system ID and the one-byte isisCircLevelIDOctet for this circuit, i.e., the value that would be proposed for the circuit ID. On other circuit types, the value returned is the zero- length OCTET STRING.")
_IsisCircLevelDesIS_Type = IsisCircuitID
_IsisCircLevelDesIS_Object = MibTableColumn
isisCircLevelDesIS = _IsisCircLevelDesIS_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1, 7),
    _IsisCircLevelDesIS_Type()
)
isisCircLevelDesIS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisCircLevelDesIS.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelDesIS.setReference("{ISIS.aoi l2DesignatedIntermediateSystem (75)}")
if mibBuilder.loadTexts:
    isisCircLevelDesIS.setDescription("The ID of the LAN-Designated Intermediate System on this circuit at this level. If, for any reason, this system is not partaking in the relevant Designated Intermediate System election process, then the value returned is the zero-length OCTET STRING.")


class _IsisCircLevelHelloMultiplier_Type(Unsigned32):
    """Custom type isisCircLevelHelloMultiplier based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 100),
    )


_IsisCircLevelHelloMultiplier_Type.__name__ = "Unsigned32"
_IsisCircLevelHelloMultiplier_Object = MibTableColumn
isisCircLevelHelloMultiplier = _IsisCircLevelHelloMultiplier_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1, 8),
    _IsisCircLevelHelloMultiplier_Type()
)
isisCircLevelHelloMultiplier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisCircLevelHelloMultiplier.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelHelloMultiplier.setReference("{ISIS.aoi iSISHelloTimer (45)}")
if mibBuilder.loadTexts:
    isisCircLevelHelloMultiplier.setDescription("This value is multiplied by the corresponding HelloTimer, and the result in seconds (rounded up) is used as the holding time in transmitted hellos, to be used by receivers of hello packets from this IS.")


class _IsisCircLevelHelloTimer_Type(Unsigned32):
    """Custom type isisCircLevelHelloTimer based on Unsigned32"""
    defaultValue = 3000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 600000),
    )


_IsisCircLevelHelloTimer_Type.__name__ = "Unsigned32"
_IsisCircLevelHelloTimer_Object = MibTableColumn
isisCircLevelHelloTimer = _IsisCircLevelHelloTimer_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1, 9),
    _IsisCircLevelHelloTimer_Type()
)
isisCircLevelHelloTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisCircLevelHelloTimer.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelHelloTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    isisCircLevelHelloTimer.setReference("{ISIS.aoi iSISHelloTimer (45)}")
if mibBuilder.loadTexts:
    isisCircLevelHelloTimer.setDescription("Maximum period, in milliseconds, between IIH PDUs on multiaccess networks at this level for LANs. The value at L1 is used as the period between Hellos on L1L2 point-to-point circuits. Setting this value at level 2 on an L1L2 point-to-point circuit will result in an error of InconsistentValue. This object follows the ResettingTimer behavior.")


class _IsisCircLevelDRHelloTimer_Type(Unsigned32):
    """Custom type isisCircLevelDRHelloTimer based on Unsigned32"""
    defaultValue = 1000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 120000),
    )


_IsisCircLevelDRHelloTimer_Type.__name__ = "Unsigned32"
_IsisCircLevelDRHelloTimer_Object = MibTableColumn
isisCircLevelDRHelloTimer = _IsisCircLevelDRHelloTimer_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1, 10),
    _IsisCircLevelDRHelloTimer_Type()
)
isisCircLevelDRHelloTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisCircLevelDRHelloTimer.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelDRHelloTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    isisCircLevelDRHelloTimer.setReference("{ISIS.aoi iSISHelloTimer (45)}")
if mibBuilder.loadTexts:
    isisCircLevelDRHelloTimer.setDescription("Period, in milliseconds, between Hello PDUs on multiaccess networks when this IS is the Designated Intermediate System. This object follows the ResettingTimer behavior.")


class _IsisCircLevelLSPThrottle_Type(IsisUnsigned16TC):
    """Custom type isisCircLevelLSPThrottle based on IsisUnsigned16TC"""
    defaultValue = 30

    subtypeSpec = IsisUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_IsisCircLevelLSPThrottle_Type.__name__ = "IsisUnsigned16TC"
_IsisCircLevelLSPThrottle_Object = MibTableColumn
isisCircLevelLSPThrottle = _IsisCircLevelLSPThrottle_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1, 11),
    _IsisCircLevelLSPThrottle_Type()
)
isisCircLevelLSPThrottle.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisCircLevelLSPThrottle.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelLSPThrottle.setUnits("milliseconds")
if mibBuilder.loadTexts:
    isisCircLevelLSPThrottle.setReference("{ISIS.aoi minimumBroadcastLSPTransmissionInterval (5)}")
if mibBuilder.loadTexts:
    isisCircLevelLSPThrottle.setDescription("Minimal interval of time, in milliseconds, between transmissions of LSPs on an interface at this level.")


class _IsisCircLevelMinLSPRetransInt_Type(Unsigned32):
    """Custom type isisCircLevelMinLSPRetransInt based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 300),
    )


_IsisCircLevelMinLSPRetransInt_Type.__name__ = "Unsigned32"
_IsisCircLevelMinLSPRetransInt_Object = MibTableColumn
isisCircLevelMinLSPRetransInt = _IsisCircLevelMinLSPRetransInt_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1, 12),
    _IsisCircLevelMinLSPRetransInt_Type()
)
isisCircLevelMinLSPRetransInt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisCircLevelMinLSPRetransInt.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelMinLSPRetransInt.setUnits("seconds")
if mibBuilder.loadTexts:
    isisCircLevelMinLSPRetransInt.setReference("{ISIS.aoi minimumLSPTransmissionInterval (5)}")
if mibBuilder.loadTexts:
    isisCircLevelMinLSPRetransInt.setDescription("Minimum interval, in seconds, between re-transmission of an LSP at this level. This object follows the ResettingTimer behavior. Note that isisCircLevelLSPThrottle controls how fast we send back-to-back LSPs. This variable controls how fast we re-send the same LSP.")


class _IsisCircLevelCSNPInterval_Type(Unsigned32):
    """Custom type isisCircLevelCSNPInterval based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_IsisCircLevelCSNPInterval_Type.__name__ = "Unsigned32"
_IsisCircLevelCSNPInterval_Object = MibTableColumn
isisCircLevelCSNPInterval = _IsisCircLevelCSNPInterval_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1, 13),
    _IsisCircLevelCSNPInterval_Type()
)
isisCircLevelCSNPInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisCircLevelCSNPInterval.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelCSNPInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    isisCircLevelCSNPInterval.setReference("{ISIS.aoi completeSNPInterval (8)}")
if mibBuilder.loadTexts:
    isisCircLevelCSNPInterval.setDescription("Interval of time, in seconds, between periodic transmission of a complete set of CSNPs on multiaccess networks if this router is the designated router at this level. This object follows the ResettingTimer behavior.")


class _IsisCircLevelPartSNPInterval_Type(Unsigned32):
    """Custom type isisCircLevelPartSNPInterval based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 120),
    )


_IsisCircLevelPartSNPInterval_Type.__name__ = "Unsigned32"
_IsisCircLevelPartSNPInterval_Object = MibTableColumn
isisCircLevelPartSNPInterval = _IsisCircLevelPartSNPInterval_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 4, 1, 1, 14),
    _IsisCircLevelPartSNPInterval_Type()
)
isisCircLevelPartSNPInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    isisCircLevelPartSNPInterval.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLevelPartSNPInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    isisCircLevelPartSNPInterval.setReference("{ISIS.aoi partialSNPInterval (14)}")
if mibBuilder.loadTexts:
    isisCircLevelPartSNPInterval.setDescription("Minimum interval, in seconds, between sending Partial Sequence Number PDUs at this level. This object follows the ResettingTimer behavior.")
_IsisCounters_ObjectIdentity = ObjectIdentity
isisCounters = _IsisCounters_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 1, 5)
)
_IsisSystemCounterTable_Object = MibTable
isisSystemCounterTable = _IsisSystemCounterTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1)
)
if mibBuilder.loadTexts:
    isisSystemCounterTable.setStatus("current")
if mibBuilder.loadTexts:
    isisSystemCounterTable.setDescription("System-wide counters for this Intermediate System.")
_IsisSystemCounterEntry_Object = MibTableRow
isisSystemCounterEntry = _IsisSystemCounterEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1, 1)
)
isisSystemCounterEntry.setIndexNames(
    (0, "ISIS-MIB", "isisSysStatLevel"),
)
if mibBuilder.loadTexts:
    isisSystemCounterEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisSystemCounterEntry.setDescription("System-wide IS-IS counters.")
_IsisSysStatLevel_Type = IsisISLevel
_IsisSysStatLevel_Object = MibTableColumn
isisSysStatLevel = _IsisSysStatLevel_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1, 1, 1),
    _IsisSysStatLevel_Type()
)
isisSysStatLevel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisSysStatLevel.setStatus("current")
if mibBuilder.loadTexts:
    isisSysStatLevel.setDescription("The level that this entry describes.")
_IsisSysStatCorrLSPs_Type = Counter32
_IsisSysStatCorrLSPs_Object = MibTableColumn
isisSysStatCorrLSPs = _IsisSysStatCorrLSPs_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1, 1, 2),
    _IsisSysStatCorrLSPs_Type()
)
isisSysStatCorrLSPs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysStatCorrLSPs.setStatus("current")
if mibBuilder.loadTexts:
    isisSysStatCorrLSPs.setUnits("Number of corrupted in-memory frames")
if mibBuilder.loadTexts:
    isisSysStatCorrLSPs.setReference("{ISIS.aoi corruptedLSPsDetected (19)}")
if mibBuilder.loadTexts:
    isisSysStatCorrLSPs.setDescription("Number of corrupted in-memory LSPs detected. LSPs received from the wire with a bad checksum are silently dropped and are not counted. LSPs received from the wire with parse errors are counted by isisSysStatLSPErrors.")
_IsisSysStatAuthTypeFails_Type = Counter32
_IsisSysStatAuthTypeFails_Object = MibTableColumn
isisSysStatAuthTypeFails = _IsisSysStatAuthTypeFails_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1, 1, 3),
    _IsisSysStatAuthTypeFails_Type()
)
isisSysStatAuthTypeFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysStatAuthTypeFails.setStatus("current")
if mibBuilder.loadTexts:
    isisSysStatAuthTypeFails.setUnits("Number of frames with authentication type mismatches")
if mibBuilder.loadTexts:
    isisSysStatAuthTypeFails.setDescription("The number of authentication type mismatches recognized by this Intermediate System.")
_IsisSysStatAuthFails_Type = Counter32
_IsisSysStatAuthFails_Object = MibTableColumn
isisSysStatAuthFails = _IsisSysStatAuthFails_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1, 1, 4),
    _IsisSysStatAuthFails_Type()
)
isisSysStatAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysStatAuthFails.setStatus("current")
if mibBuilder.loadTexts:
    isisSysStatAuthFails.setUnits("Number of frames with authentication key failures")
if mibBuilder.loadTexts:
    isisSysStatAuthFails.setDescription("The number of authentication key failures recognized by this Intermediate System.")
_IsisSysStatLSPDbaseOloads_Type = Counter32
_IsisSysStatLSPDbaseOloads_Object = MibTableColumn
isisSysStatLSPDbaseOloads = _IsisSysStatLSPDbaseOloads_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1, 1, 5),
    _IsisSysStatLSPDbaseOloads_Type()
)
isisSysStatLSPDbaseOloads.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysStatLSPDbaseOloads.setStatus("current")
if mibBuilder.loadTexts:
    isisSysStatLSPDbaseOloads.setReference("{ISIS.aoi lSPL1DatabaseOverloads (20)}")
if mibBuilder.loadTexts:
    isisSysStatLSPDbaseOloads.setDescription("Number of times the LSP database has become overloaded.")
_IsisSysStatManAddrDropFromAreas_Type = Counter32
_IsisSysStatManAddrDropFromAreas_Object = MibTableColumn
isisSysStatManAddrDropFromAreas = _IsisSysStatManAddrDropFromAreas_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1, 1, 6),
    _IsisSysStatManAddrDropFromAreas_Type()
)
isisSysStatManAddrDropFromAreas.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysStatManAddrDropFromAreas.setStatus("current")
if mibBuilder.loadTexts:
    isisSysStatManAddrDropFromAreas.setReference("{ISIS.aoi manualAddressesDroppedFromArea (21)}")
if mibBuilder.loadTexts:
    isisSysStatManAddrDropFromAreas.setDescription("Number of times a manual address has been dropped from the area.")
_IsisSysStatAttmptToExMaxSeqNums_Type = Counter32
_IsisSysStatAttmptToExMaxSeqNums_Object = MibTableColumn
isisSysStatAttmptToExMaxSeqNums = _IsisSysStatAttmptToExMaxSeqNums_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1, 1, 7),
    _IsisSysStatAttmptToExMaxSeqNums_Type()
)
isisSysStatAttmptToExMaxSeqNums.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysStatAttmptToExMaxSeqNums.setStatus("current")
if mibBuilder.loadTexts:
    isisSysStatAttmptToExMaxSeqNums.setReference("{ISIS.aoi attemptsToExceedmaximumSequenceNumber (22)}")
if mibBuilder.loadTexts:
    isisSysStatAttmptToExMaxSeqNums.setDescription("Number of times the IS has attempted to exceed the maximum sequence number.")
_IsisSysStatSeqNumSkips_Type = Counter32
_IsisSysStatSeqNumSkips_Object = MibTableColumn
isisSysStatSeqNumSkips = _IsisSysStatSeqNumSkips_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1, 1, 8),
    _IsisSysStatSeqNumSkips_Type()
)
isisSysStatSeqNumSkips.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysStatSeqNumSkips.setStatus("current")
if mibBuilder.loadTexts:
    isisSysStatSeqNumSkips.setReference("{ISIS.aoi sequenceNumberSkips (23)}")
if mibBuilder.loadTexts:
    isisSysStatSeqNumSkips.setDescription("Number of times a sequence number skip has occurred.")
_IsisSysStatOwnLSPPurges_Type = Counter32
_IsisSysStatOwnLSPPurges_Object = MibTableColumn
isisSysStatOwnLSPPurges = _IsisSysStatOwnLSPPurges_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1, 1, 9),
    _IsisSysStatOwnLSPPurges_Type()
)
isisSysStatOwnLSPPurges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysStatOwnLSPPurges.setStatus("current")
if mibBuilder.loadTexts:
    isisSysStatOwnLSPPurges.setReference("{ISIS.aoi ownLSPPurges (24)}")
if mibBuilder.loadTexts:
    isisSysStatOwnLSPPurges.setDescription("Number of times a zero-aged copy of the system's own LSP is received from some other node.")
_IsisSysStatIDFieldLenMismatches_Type = Counter32
_IsisSysStatIDFieldLenMismatches_Object = MibTableColumn
isisSysStatIDFieldLenMismatches = _IsisSysStatIDFieldLenMismatches_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1, 1, 10),
    _IsisSysStatIDFieldLenMismatches_Type()
)
isisSysStatIDFieldLenMismatches.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysStatIDFieldLenMismatches.setStatus("current")
if mibBuilder.loadTexts:
    isisSysStatIDFieldLenMismatches.setUnits("Number of frames with ID length mismatches")
if mibBuilder.loadTexts:
    isisSysStatIDFieldLenMismatches.setReference("{ISIS.aoi iDFieldLengthMismatches (25)}")
if mibBuilder.loadTexts:
    isisSysStatIDFieldLenMismatches.setDescription("Number of times a PDU is received with a different value for ID field length from that of the receiving system.")
_IsisSysStatPartChanges_Type = Counter32
_IsisSysStatPartChanges_Object = MibTableColumn
isisSysStatPartChanges = _IsisSysStatPartChanges_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1, 1, 11),
    _IsisSysStatPartChanges_Type()
)
isisSysStatPartChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysStatPartChanges.setStatus("current")
if mibBuilder.loadTexts:
    isisSysStatPartChanges.setDescription("Partition changes.")
_IsisSysStatSPFRuns_Type = Counter32
_IsisSysStatSPFRuns_Object = MibTableColumn
isisSysStatSPFRuns = _IsisSysStatSPFRuns_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1, 1, 12),
    _IsisSysStatSPFRuns_Type()
)
isisSysStatSPFRuns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysStatSPFRuns.setStatus("current")
if mibBuilder.loadTexts:
    isisSysStatSPFRuns.setDescription("Number of times we ran SPF at this level.")
_IsisSysStatLSPErrors_Type = Counter32
_IsisSysStatLSPErrors_Object = MibTableColumn
isisSysStatLSPErrors = _IsisSysStatLSPErrors_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 1, 1, 13),
    _IsisSysStatLSPErrors_Type()
)
isisSysStatLSPErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisSysStatLSPErrors.setStatus("current")
if mibBuilder.loadTexts:
    isisSysStatLSPErrors.setUnits("Number of frames with errors that we have received")
if mibBuilder.loadTexts:
    isisSysStatLSPErrors.setDescription("Number of LSPs with errors we have received.")
_IsisCircuitCounterTable_Object = MibTable
isisCircuitCounterTable = _IsisCircuitCounterTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 2)
)
if mibBuilder.loadTexts:
    isisCircuitCounterTable.setStatus("current")
if mibBuilder.loadTexts:
    isisCircuitCounterTable.setDescription("Circuit specific counters for this Intermediate System.")
_IsisCircuitCounterEntry_Object = MibTableRow
isisCircuitCounterEntry = _IsisCircuitCounterEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 2, 1)
)
isisCircuitCounterEntry.setIndexNames(
    (0, "ISIS-MIB", "isisCircIndex"),
    (0, "ISIS-MIB", "isisCircuitType"),
)
if mibBuilder.loadTexts:
    isisCircuitCounterEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisCircuitCounterEntry.setDescription("An isisCircuitCounterEntry exists for each circuit used by Integrated IS-IS on this system.")


class _IsisCircuitType_Type(Integer32):
    """Custom type isisCircuitType based on Integer32"""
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


_IsisCircuitType_Type.__name__ = "Integer32"
_IsisCircuitType_Object = MibTableColumn
isisCircuitType = _IsisCircuitType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 2, 1, 1),
    _IsisCircuitType_Type()
)
isisCircuitType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisCircuitType.setStatus("current")
if mibBuilder.loadTexts:
    isisCircuitType.setDescription("What type of circuit saw these counts? The point-to-point Hello PDU includes both L1 and L2, and ISs form a single adjacency on point-to-point links. Thus, we combine counts on point-to-point links into one group.")
_IsisCircAdjChanges_Type = Counter32
_IsisCircAdjChanges_Object = MibTableColumn
isisCircAdjChanges = _IsisCircAdjChanges_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 2, 1, 2),
    _IsisCircAdjChanges_Type()
)
isisCircAdjChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisCircAdjChanges.setStatus("current")
if mibBuilder.loadTexts:
    isisCircAdjChanges.setReference("{ISIS.aoi changesInAdjacencyState (40)}")
if mibBuilder.loadTexts:
    isisCircAdjChanges.setDescription("The number of times an adjacency state change has occurred on this circuit.")
_IsisCircNumAdj_Type = Unsigned32
_IsisCircNumAdj_Object = MibTableColumn
isisCircNumAdj = _IsisCircNumAdj_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 2, 1, 3),
    _IsisCircNumAdj_Type()
)
isisCircNumAdj.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisCircNumAdj.setStatus("current")
if mibBuilder.loadTexts:
    isisCircNumAdj.setReference("{ISIS.aoi changesInAdjacencyState (40)}")
if mibBuilder.loadTexts:
    isisCircNumAdj.setDescription("The number of adjacencies on this circuit.")
_IsisCircInitFails_Type = Counter32
_IsisCircInitFails_Object = MibTableColumn
isisCircInitFails = _IsisCircInitFails_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 2, 1, 4),
    _IsisCircInitFails_Type()
)
isisCircInitFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisCircInitFails.setStatus("current")
if mibBuilder.loadTexts:
    isisCircInitFails.setDescription("The number of times initialization of this circuit has failed. This counts events such as PPP NCP failures. Failures to form an adjacency are counted by isisCircRejAdjs.")
_IsisCircRejAdjs_Type = Counter32
_IsisCircRejAdjs_Object = MibTableColumn
isisCircRejAdjs = _IsisCircRejAdjs_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 2, 1, 5),
    _IsisCircRejAdjs_Type()
)
isisCircRejAdjs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisCircRejAdjs.setStatus("current")
if mibBuilder.loadTexts:
    isisCircRejAdjs.setReference("{ISIS.aoi rejectedAdjacencies (42)}")
if mibBuilder.loadTexts:
    isisCircRejAdjs.setDescription("The number of times an adjacency has been rejected on this circuit.")
_IsisCircIDFieldLenMismatches_Type = Counter32
_IsisCircIDFieldLenMismatches_Object = MibTableColumn
isisCircIDFieldLenMismatches = _IsisCircIDFieldLenMismatches_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 2, 1, 6),
    _IsisCircIDFieldLenMismatches_Type()
)
isisCircIDFieldLenMismatches.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisCircIDFieldLenMismatches.setStatus("current")
if mibBuilder.loadTexts:
    isisCircIDFieldLenMismatches.setUnits("Number of frames with ID field length mismatch")
if mibBuilder.loadTexts:
    isisCircIDFieldLenMismatches.setReference("{ISIS.aoi iDFieldLengthMismatches (25)}")
if mibBuilder.loadTexts:
    isisCircIDFieldLenMismatches.setDescription("The number of times an IS-IS control PDU with an ID field length different from that for this system has been received.")
_IsisCircMaxAreaAddrMismatches_Type = Counter32
_IsisCircMaxAreaAddrMismatches_Object = MibTableColumn
isisCircMaxAreaAddrMismatches = _IsisCircMaxAreaAddrMismatches_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 2, 1, 7),
    _IsisCircMaxAreaAddrMismatches_Type()
)
isisCircMaxAreaAddrMismatches.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisCircMaxAreaAddrMismatches.setStatus("current")
if mibBuilder.loadTexts:
    isisCircMaxAreaAddrMismatches.setReference("{ISIS.aoi iDFieldLengthMismatches (25)}")
if mibBuilder.loadTexts:
    isisCircMaxAreaAddrMismatches.setDescription("The number of times an IS-IS control PDU with a max area address field different from that for this system has been received.")
_IsisCircAuthTypeFails_Type = Counter32
_IsisCircAuthTypeFails_Object = MibTableColumn
isisCircAuthTypeFails = _IsisCircAuthTypeFails_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 2, 1, 8),
    _IsisCircAuthTypeFails_Type()
)
isisCircAuthTypeFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisCircAuthTypeFails.setStatus("current")
if mibBuilder.loadTexts:
    isisCircAuthTypeFails.setDescription("The number of times an IS-IS control PDU with an auth type field different from that for this system has been received.")
_IsisCircAuthFails_Type = Counter32
_IsisCircAuthFails_Object = MibTableColumn
isisCircAuthFails = _IsisCircAuthFails_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 2, 1, 9),
    _IsisCircAuthFails_Type()
)
isisCircAuthFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisCircAuthFails.setStatus("current")
if mibBuilder.loadTexts:
    isisCircAuthFails.setDescription("The number of times an IS-IS control PDU with the correct auth type has failed to pass authentication validation.")
_IsisCircLANDesISChanges_Type = Counter32
_IsisCircLANDesISChanges_Object = MibTableColumn
isisCircLANDesISChanges = _IsisCircLANDesISChanges_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 2, 1, 10),
    _IsisCircLANDesISChanges_Type()
)
isisCircLANDesISChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisCircLANDesISChanges.setStatus("current")
if mibBuilder.loadTexts:
    isisCircLANDesISChanges.setDescription("The number of times the Designated IS has changed on this circuit at this level. If the circuit is point to point, this count is zero.")
_IsisPacketCounterTable_Object = MibTable
isisPacketCounterTable = _IsisPacketCounterTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 3)
)
if mibBuilder.loadTexts:
    isisPacketCounterTable.setStatus("current")
if mibBuilder.loadTexts:
    isisPacketCounterTable.setDescription("Information about IS-IS protocol traffic at one level, on one circuit, in one direction.")
_IsisPacketCounterEntry_Object = MibTableRow
isisPacketCounterEntry = _IsisPacketCounterEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 3, 1)
)
isisPacketCounterEntry.setIndexNames(
    (0, "ISIS-MIB", "isisCircIndex"),
    (0, "ISIS-MIB", "isisPacketCountLevel"),
    (0, "ISIS-MIB", "isisPacketCountDirection"),
)
if mibBuilder.loadTexts:
    isisPacketCounterEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisPacketCounterEntry.setDescription("Information about IS-IS protocol traffic at one level, on one circuit, in one direction.")
_IsisPacketCountLevel_Type = IsisISLevel
_IsisPacketCountLevel_Object = MibTableColumn
isisPacketCountLevel = _IsisPacketCountLevel_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 3, 1, 1),
    _IsisPacketCountLevel_Type()
)
isisPacketCountLevel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisPacketCountLevel.setStatus("current")
if mibBuilder.loadTexts:
    isisPacketCountLevel.setDescription("The level at which these PDU counts have been collected.")


class _IsisPacketCountDirection_Type(Integer32):
    """Custom type isisPacketCountDirection based on Integer32"""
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


_IsisPacketCountDirection_Type.__name__ = "Integer32"
_IsisPacketCountDirection_Object = MibTableColumn
isisPacketCountDirection = _IsisPacketCountDirection_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 3, 1, 2),
    _IsisPacketCountDirection_Type()
)
isisPacketCountDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisPacketCountDirection.setStatus("current")
if mibBuilder.loadTexts:
    isisPacketCountDirection.setDescription("Were we sending or receiving these PDUs?")
_IsisPacketCountIIHello_Type = Counter32
_IsisPacketCountIIHello_Object = MibTableColumn
isisPacketCountIIHello = _IsisPacketCountIIHello_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 3, 1, 3),
    _IsisPacketCountIIHello_Type()
)
isisPacketCountIIHello.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisPacketCountIIHello.setStatus("current")
if mibBuilder.loadTexts:
    isisPacketCountIIHello.setUnits("Number of IS-IS Hellos frames seen in this direction at this level")
if mibBuilder.loadTexts:
    isisPacketCountIIHello.setReference("{ISIS.aoi iSISControlPDUsSent (43)}")
if mibBuilder.loadTexts:
    isisPacketCountIIHello.setDescription("The number of IS-IS Hello PDUs seen in this direction at this level. Point-to-Point IIH PDUs are counted at the lowest enabled level: at L1 on L1 or L1L2 circuits, and at L2 otherwise.")
_IsisPacketCountISHello_Type = Counter32
_IsisPacketCountISHello_Object = MibTableColumn
isisPacketCountISHello = _IsisPacketCountISHello_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 3, 1, 4),
    _IsisPacketCountISHello_Type()
)
isisPacketCountISHello.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisPacketCountISHello.setStatus("current")
if mibBuilder.loadTexts:
    isisPacketCountISHello.setUnits("Number of ES-IS frames seen in this direction at this level.")
if mibBuilder.loadTexts:
    isisPacketCountISHello.setDescription("The number of ES-IS Hello PDUs seen in this direction. ISH PDUs are counted at the lowest enabled level: at L1 on L1 or L1L2 circuits, and at L2 otherwise.")
_IsisPacketCountESHello_Type = Counter32
_IsisPacketCountESHello_Object = MibTableColumn
isisPacketCountESHello = _IsisPacketCountESHello_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 3, 1, 5),
    _IsisPacketCountESHello_Type()
)
isisPacketCountESHello.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisPacketCountESHello.setStatus("current")
if mibBuilder.loadTexts:
    isisPacketCountESHello.setUnits("Number of ES Hello frames seen in this direction at this level")
if mibBuilder.loadTexts:
    isisPacketCountESHello.setDescription("The number of ES Hello PDUs seen in this direction. ESH PDUs are counted at the lowest enabled level: at L1 on L1 or L1L2 circuits, and at L2 otherwise.")
_IsisPacketCountLSP_Type = Counter32
_IsisPacketCountLSP_Object = MibTableColumn
isisPacketCountLSP = _IsisPacketCountLSP_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 3, 1, 6),
    _IsisPacketCountLSP_Type()
)
isisPacketCountLSP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisPacketCountLSP.setStatus("current")
if mibBuilder.loadTexts:
    isisPacketCountLSP.setUnits("Number of IS-IS LSP frames seen in this direction at this level")
if mibBuilder.loadTexts:
    isisPacketCountLSP.setReference("{ISIS.aoi iSISControlPDUsSent (43)}")
if mibBuilder.loadTexts:
    isisPacketCountLSP.setDescription("The number of IS-IS LSPs seen in this direction at this level.")
_IsisPacketCountCSNP_Type = Counter32
_IsisPacketCountCSNP_Object = MibTableColumn
isisPacketCountCSNP = _IsisPacketCountCSNP_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 3, 1, 7),
    _IsisPacketCountCSNP_Type()
)
isisPacketCountCSNP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisPacketCountCSNP.setStatus("current")
if mibBuilder.loadTexts:
    isisPacketCountCSNP.setUnits("Number of IS-IS CSNP frames seen in this direction at this level")
if mibBuilder.loadTexts:
    isisPacketCountCSNP.setReference("{ISIS.aoi iSISControlPDUsSent (43)}")
if mibBuilder.loadTexts:
    isisPacketCountCSNP.setDescription("The number of IS-IS CSNPs seen in this direction at this level.")
_IsisPacketCountPSNP_Type = Counter32
_IsisPacketCountPSNP_Object = MibTableColumn
isisPacketCountPSNP = _IsisPacketCountPSNP_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 3, 1, 8),
    _IsisPacketCountPSNP_Type()
)
isisPacketCountPSNP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisPacketCountPSNP.setStatus("current")
if mibBuilder.loadTexts:
    isisPacketCountPSNP.setUnits("Number of IS-IS PSNP frames seen in this direction at this level")
if mibBuilder.loadTexts:
    isisPacketCountPSNP.setReference("{ISIS.aoi iSISControlPDUsSent (43)}")
if mibBuilder.loadTexts:
    isisPacketCountPSNP.setDescription("The number of IS-IS PSNPs seen in this direction at this level.")
_IsisPacketCountUnknown_Type = Counter32
_IsisPacketCountUnknown_Object = MibTableColumn
isisPacketCountUnknown = _IsisPacketCountUnknown_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 5, 3, 1, 9),
    _IsisPacketCountUnknown_Type()
)
isisPacketCountUnknown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisPacketCountUnknown.setStatus("current")
if mibBuilder.loadTexts:
    isisPacketCountUnknown.setUnits("Number of unknown IS-IS frames seen at this level")
if mibBuilder.loadTexts:
    isisPacketCountUnknown.setReference("{ISIS.aoi iSISControlPDUsSent (43)}")
if mibBuilder.loadTexts:
    isisPacketCountUnknown.setDescription("The number of unknown IS-IS PDUs seen at this level.")
_IsisISAdj_ObjectIdentity = ObjectIdentity
isisISAdj = _IsisISAdj_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 1, 6)
)
_IsisISAdjTable_Object = MibTable
isisISAdjTable = _IsisISAdjTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 1)
)
if mibBuilder.loadTexts:
    isisISAdjTable.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjTable.setDescription("The table of adjacencies to Intermediate Systems.")
_IsisISAdjEntry_Object = MibTableRow
isisISAdjEntry = _IsisISAdjEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 1, 1)
)
isisISAdjEntry.setIndexNames(
    (0, "ISIS-MIB", "isisCircIndex"),
    (0, "ISIS-MIB", "isisISAdjIndex"),
)
if mibBuilder.loadTexts:
    isisISAdjEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjEntry.setDescription("Each entry corresponds to one adjacency to an Intermediate System on this system. Dynamically learned rows do not survive an agent reboot.")


class _IsisISAdjIndex_Type(Unsigned32):
    """Custom type isisISAdjIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_IsisISAdjIndex_Type.__name__ = "Unsigned32"
_IsisISAdjIndex_Object = MibTableColumn
isisISAdjIndex = _IsisISAdjIndex_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 1, 1, 1),
    _IsisISAdjIndex_Type()
)
isisISAdjIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisISAdjIndex.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjIndex.setDescription("A unique value identifying the IS adjacency from all other such adjacencies on this circuit. This value is automatically assigned by the system when the adjacency is created.")


class _IsisISAdjState_Type(Integer32):
    """Custom type isisISAdjState based on Integer32"""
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


_IsisISAdjState_Type.__name__ = "Integer32"
_IsisISAdjState_Object = MibTableColumn
isisISAdjState = _IsisISAdjState_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 1, 1, 2),
    _IsisISAdjState_Type()
)
isisISAdjState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisISAdjState.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjState.setReference("{ISIS.aoi adjacencyState (78)}")
if mibBuilder.loadTexts:
    isisISAdjState.setDescription("The state of the adjacency.")


class _IsisISAdj3WayState_Type(Integer32):
    """Custom type isisISAdj3WayState based on Integer32"""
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


_IsisISAdj3WayState_Type.__name__ = "Integer32"
_IsisISAdj3WayState_Object = MibTableColumn
isisISAdj3WayState = _IsisISAdj3WayState_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 1, 1, 3),
    _IsisISAdj3WayState_Type()
)
isisISAdj3WayState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisISAdj3WayState.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdj3WayState.setReference("{ RFC 3373 }")
if mibBuilder.loadTexts:
    isisISAdj3WayState.setDescription("The 3Way state of the adjacency. These are picked to match the historical on-the-wire representation of the 3Way state and are not intended to match isisISAdjState.")
_IsisISAdjNeighSNPAAddress_Type = IsisOSINSAddress
_IsisISAdjNeighSNPAAddress_Object = MibTableColumn
isisISAdjNeighSNPAAddress = _IsisISAdjNeighSNPAAddress_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 1, 1, 4),
    _IsisISAdjNeighSNPAAddress_Type()
)
isisISAdjNeighSNPAAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisISAdjNeighSNPAAddress.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjNeighSNPAAddress.setReference("{ISIS.aoi neighbourSNPAAddress (79)}")
if mibBuilder.loadTexts:
    isisISAdjNeighSNPAAddress.setDescription("The SNPA address of the neighboring system.")


class _IsisISAdjNeighSysType_Type(Integer32):
    """Custom type isisISAdjNeighSysType based on Integer32"""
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


_IsisISAdjNeighSysType_Type.__name__ = "Integer32"
_IsisISAdjNeighSysType_Object = MibTableColumn
isisISAdjNeighSysType = _IsisISAdjNeighSysType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 1, 1, 5),
    _IsisISAdjNeighSysType_Type()
)
isisISAdjNeighSysType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisISAdjNeighSysType.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjNeighSysType.setReference("{ISIS.aoi neighbourSystemType (80)}")
if mibBuilder.loadTexts:
    isisISAdjNeighSysType.setDescription("The type of the neighboring system.")
_IsisISAdjNeighSysID_Type = IsisSystemID
_IsisISAdjNeighSysID_Object = MibTableColumn
isisISAdjNeighSysID = _IsisISAdjNeighSysID_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 1, 1, 6),
    _IsisISAdjNeighSysID_Type()
)
isisISAdjNeighSysID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisISAdjNeighSysID.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjNeighSysID.setReference("{ISIS.aoi neighbourSystemIds (83)}")
if mibBuilder.loadTexts:
    isisISAdjNeighSysID.setDescription("The system ID of the neighboring Intermediate System.")
_IsisISAdjNbrExtendedCircID_Type = Unsigned32
_IsisISAdjNbrExtendedCircID_Object = MibTableColumn
isisISAdjNbrExtendedCircID = _IsisISAdjNbrExtendedCircID_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 1, 1, 7),
    _IsisISAdjNbrExtendedCircID_Type()
)
isisISAdjNbrExtendedCircID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisISAdjNbrExtendedCircID.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjNbrExtendedCircID.setDescription("The 4-byte Extended Circuit ID learned from the Neighbor during 3-way handshake, or 0.")
_IsisISAdjUsage_Type = IsisLevel
_IsisISAdjUsage_Object = MibTableColumn
isisISAdjUsage = _IsisISAdjUsage_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 1, 1, 8),
    _IsisISAdjUsage_Type()
)
isisISAdjUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisISAdjUsage.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjUsage.setReference("{ISIS.aoi adjacencyUsage (82)}")
if mibBuilder.loadTexts:
    isisISAdjUsage.setDescription("How is the adjacency used? On a point-to-point link, this might be level1and2, but on a LAN, the usage will be level1 on the adjacency between peers at L1, and level2 for the adjacency between peers at L2.")


class _IsisISAdjHoldTimer_Type(IsisUnsigned16TC):
    """Custom type isisISAdjHoldTimer based on IsisUnsigned16TC"""
    subtypeSpec = IsisUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_IsisISAdjHoldTimer_Type.__name__ = "IsisUnsigned16TC"
_IsisISAdjHoldTimer_Object = MibTableColumn
isisISAdjHoldTimer = _IsisISAdjHoldTimer_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 1, 1, 9),
    _IsisISAdjHoldTimer_Type()
)
isisISAdjHoldTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisISAdjHoldTimer.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjHoldTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    isisISAdjHoldTimer.setReference("{ISIS.aoi holdingTimer (85)}")
if mibBuilder.loadTexts:
    isisISAdjHoldTimer.setDescription("The holding time, in seconds, for this adjacency. This value is based on received IIH PDUs and the elapsed time since receipt.")
_IsisISAdjNeighPriority_Type = IsisISPriority
_IsisISAdjNeighPriority_Object = MibTableColumn
isisISAdjNeighPriority = _IsisISAdjNeighPriority_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 1, 1, 10),
    _IsisISAdjNeighPriority_Type()
)
isisISAdjNeighPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisISAdjNeighPriority.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjNeighPriority.setReference("{ISIS.aoi lANPriority (86)}")
if mibBuilder.loadTexts:
    isisISAdjNeighPriority.setDescription("Priority of the neighboring Intermediate System for becoming the Designated Intermediate System.")
_IsisISAdjLastUpTime_Type = TimeStamp
_IsisISAdjLastUpTime_Object = MibTableColumn
isisISAdjLastUpTime = _IsisISAdjLastUpTime_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 1, 1, 11),
    _IsisISAdjLastUpTime_Type()
)
isisISAdjLastUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisISAdjLastUpTime.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjLastUpTime.setDescription("When the adjacency most recently entered the state 'up', measured in hundredths of a second since the last re-initialization of the network management subsystem. Holds 0 if the adjacency has never been in state 'up'.")
_IsisISAdjAreaAddrTable_Object = MibTable
isisISAdjAreaAddrTable = _IsisISAdjAreaAddrTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 2)
)
if mibBuilder.loadTexts:
    isisISAdjAreaAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjAreaAddrTable.setReference("{ISIS.aoi areaAddressesOfNeighbour (84)}")
if mibBuilder.loadTexts:
    isisISAdjAreaAddrTable.setDescription("This table contains the set of Area Addresses of neighboring Intermediate Systems as reported in received IIH PDUs.")
_IsisISAdjAreaAddrEntry_Object = MibTableRow
isisISAdjAreaAddrEntry = _IsisISAdjAreaAddrEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 2, 1)
)
isisISAdjAreaAddrEntry.setIndexNames(
    (0, "ISIS-MIB", "isisCircIndex"),
    (0, "ISIS-MIB", "isisISAdjIndex"),
    (0, "ISIS-MIB", "isisISAdjAreaAddrIndex"),
)
if mibBuilder.loadTexts:
    isisISAdjAreaAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjAreaAddrEntry.setDescription("Each entry contains one Area Address reported by a neighboring Intermediate System in its IIH PDUs. Dynamically learned rows do not survive an agent reboot.")


class _IsisISAdjAreaAddrIndex_Type(Unsigned32):
    """Custom type isisISAdjAreaAddrIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_IsisISAdjAreaAddrIndex_Type.__name__ = "Unsigned32"
_IsisISAdjAreaAddrIndex_Object = MibTableColumn
isisISAdjAreaAddrIndex = _IsisISAdjAreaAddrIndex_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 2, 1, 1),
    _IsisISAdjAreaAddrIndex_Type()
)
isisISAdjAreaAddrIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisISAdjAreaAddrIndex.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjAreaAddrIndex.setDescription("An index for the areas associated with one neighbor. This provides a simple way to walk the table.")
_IsisISAdjAreaAddress_Type = IsisOSINSAddress
_IsisISAdjAreaAddress_Object = MibTableColumn
isisISAdjAreaAddress = _IsisISAdjAreaAddress_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 2, 1, 2),
    _IsisISAdjAreaAddress_Type()
)
isisISAdjAreaAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisISAdjAreaAddress.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjAreaAddress.setDescription("One Area Address as reported in IIH PDUs received from the neighbor.")
_IsisISAdjIPAddrTable_Object = MibTable
isisISAdjIPAddrTable = _IsisISAdjIPAddrTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 3)
)
if mibBuilder.loadTexts:
    isisISAdjIPAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjIPAddrTable.setDescription("This table contains the set of IP Addresses of neighboring Intermediate Systems as reported in received IIH PDUs.")
_IsisISAdjIPAddrEntry_Object = MibTableRow
isisISAdjIPAddrEntry = _IsisISAdjIPAddrEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 3, 1)
)
isisISAdjIPAddrEntry.setIndexNames(
    (0, "ISIS-MIB", "isisCircIndex"),
    (0, "ISIS-MIB", "isisISAdjIndex"),
    (0, "ISIS-MIB", "isisISAdjIPAddrIndex"),
)
if mibBuilder.loadTexts:
    isisISAdjIPAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjIPAddrEntry.setDescription("Each entry contains one IP Address reported by a neighboring Intermediate System in its IIH PDUs. Dynamically learned rows do not survive an agent reboot.")


class _IsisISAdjIPAddrIndex_Type(Unsigned32):
    """Custom type isisISAdjIPAddrIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_IsisISAdjIPAddrIndex_Type.__name__ = "Unsigned32"
_IsisISAdjIPAddrIndex_Object = MibTableColumn
isisISAdjIPAddrIndex = _IsisISAdjIPAddrIndex_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 3, 1, 1),
    _IsisISAdjIPAddrIndex_Type()
)
isisISAdjIPAddrIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisISAdjIPAddrIndex.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjIPAddrIndex.setDescription("An index to this table that identifies the IP addresses to which this entry belongs.")
_IsisISAdjIPAddrType_Type = InetAddressType
_IsisISAdjIPAddrType_Object = MibTableColumn
isisISAdjIPAddrType = _IsisISAdjIPAddrType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 3, 1, 2),
    _IsisISAdjIPAddrType_Type()
)
isisISAdjIPAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisISAdjIPAddrType.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjIPAddrType.setDescription("The type of one IP Address as reported in IIH PDUs received from the neighbor.")
_IsisISAdjIPAddrAddress_Type = InetAddress
_IsisISAdjIPAddrAddress_Object = MibTableColumn
isisISAdjIPAddrAddress = _IsisISAdjIPAddrAddress_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 3, 1, 3),
    _IsisISAdjIPAddrAddress_Type()
)
isisISAdjIPAddrAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisISAdjIPAddrAddress.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjIPAddrAddress.setDescription("One IP Address as reported in IIH PDUs received from the neighbor. The type of this address is determined by the value of the isisISAdjIPAddrType object.")
_IsisISAdjProtSuppTable_Object = MibTable
isisISAdjProtSuppTable = _IsisISAdjProtSuppTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 4)
)
if mibBuilder.loadTexts:
    isisISAdjProtSuppTable.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjProtSuppTable.setDescription("This table contains the set of protocols supported by neighboring Intermediate Systems as reported in received IIH PDUs.")
_IsisISAdjProtSuppEntry_Object = MibTableRow
isisISAdjProtSuppEntry = _IsisISAdjProtSuppEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 4, 1)
)
isisISAdjProtSuppEntry.setIndexNames(
    (0, "ISIS-MIB", "isisCircIndex"),
    (0, "ISIS-MIB", "isisISAdjIndex"),
    (0, "ISIS-MIB", "isisISAdjProtSuppProtocol"),
)
if mibBuilder.loadTexts:
    isisISAdjProtSuppEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjProtSuppEntry.setDescription("Each entry contains one protocol supported by a neighboring Intermediate System as reported in its IIH PDUs. Dynamically learned rows do not survive an agent reboot.")
_IsisISAdjProtSuppProtocol_Type = IsisSupportedProtocol
_IsisISAdjProtSuppProtocol_Object = MibTableColumn
isisISAdjProtSuppProtocol = _IsisISAdjProtSuppProtocol_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 6, 4, 1, 1),
    _IsisISAdjProtSuppProtocol_Type()
)
isisISAdjProtSuppProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisISAdjProtSuppProtocol.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjProtSuppProtocol.setDescription("One supported protocol as reported in IIH PDUs received from the neighbor.")
_IsisReachAddr_ObjectIdentity = ObjectIdentity
isisReachAddr = _IsisReachAddr_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 1, 7)
)
_IsisRATable_Object = MibTable
isisRATable = _IsisRATable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 7, 1)
)
if mibBuilder.loadTexts:
    isisRATable.setStatus("current")
if mibBuilder.loadTexts:
    isisRATable.setDescription("The table of Reachable Addresses to NSAPs or Address Prefixes.")
_IsisRAEntry_Object = MibTableRow
isisRAEntry = _IsisRAEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 7, 1, 1)
)
isisRAEntry.setIndexNames(
    (0, "ISIS-MIB", "isisCircIndex"),
    (0, "ISIS-MIB", "isisRAIndex"),
)
if mibBuilder.loadTexts:
    isisRAEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisRAEntry.setDescription("Each entry defines a configured Reachable Address to an NSAP or Address Prefix. Dynamically created rows MUST survive an agent reboot.")


class _IsisRAIndex_Type(Unsigned32):
    """Custom type isisRAIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_IsisRAIndex_Type.__name__ = "Unsigned32"
_IsisRAIndex_Object = MibTableColumn
isisRAIndex = _IsisRAIndex_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 7, 1, 1, 1),
    _IsisRAIndex_Type()
)
isisRAIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisRAIndex.setStatus("current")
if mibBuilder.loadTexts:
    isisRAIndex.setDescription("The identifier for this isisRAEntry. This value must be unique amongst all Reachable Addresses on the same parent Circuit.")
_IsisRAExistState_Type = RowStatus
_IsisRAExistState_Object = MibTableColumn
isisRAExistState = _IsisRAExistState_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 7, 1, 1, 2),
    _IsisRAExistState_Type()
)
isisRAExistState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisRAExistState.setStatus("current")
if mibBuilder.loadTexts:
    isisRAExistState.setDescription("The existence state of this Reachable Address. This object follows the ManualOrAutomatic behaviors. Support for 'createAndWait' and 'notInService' is not required. A row entry cannot be modified when the value of this object is 'active'.")


class _IsisRAAdminState_Type(IsisAdminState):
    """Custom type isisRAAdminState based on IsisAdminState"""
    defaultValue = 2


_IsisRAAdminState_Type.__name__ = "IsisAdminState"
_IsisRAAdminState_Object = MibTableColumn
isisRAAdminState = _IsisRAAdminState_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 7, 1, 1, 3),
    _IsisRAAdminState_Type()
)
isisRAAdminState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisRAAdminState.setStatus("current")
if mibBuilder.loadTexts:
    isisRAAdminState.setDescription("The administrative state of the Reachable Address. This object follows the ManualOrAutomatic behaviors.")
_IsisRAAddrPrefix_Type = IsisOSINSAddress
_IsisRAAddrPrefix_Object = MibTableColumn
isisRAAddrPrefix = _IsisRAAddrPrefix_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 7, 1, 1, 4),
    _IsisRAAddrPrefix_Type()
)
isisRAAddrPrefix.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisRAAddrPrefix.setStatus("current")
if mibBuilder.loadTexts:
    isisRAAddrPrefix.setReference("{ISIS.aoi addressPrefix (98)}")
if mibBuilder.loadTexts:
    isisRAAddrPrefix.setDescription("The destination of this Reachable Address. This is an Address Prefix. This object follows the ReplaceOnlyWhileDisabled and ManualOrAutomatic behaviors.")


class _IsisRAMapType_Type(Integer32):
    """Custom type isisRAMapType based on Integer32"""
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


_IsisRAMapType_Type.__name__ = "Integer32"
_IsisRAMapType_Object = MibTableColumn
isisRAMapType = _IsisRAMapType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 7, 1, 1, 5),
    _IsisRAMapType_Type()
)
isisRAMapType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisRAMapType.setStatus("current")
if mibBuilder.loadTexts:
    isisRAMapType.setReference("{ISO10589-ISIS.aoi mappingType (107)}")
if mibBuilder.loadTexts:
    isisRAMapType.setDescription("The type of mapping to be employed to ascertain the SNPA Address that should be used in forwarding PDUs for this Reachable Address prefix. This object follows the ManualOrAutomatic behavior. The following values of mapping type are defined: none: The mapping is null because the neighbor SNPA is implicit by nature of the subnetwork (e.g., a point-to-point linkage). explicit: The subnetwork addresses in the object isisRASNPAAddress are to be used. extractIDI: The SNPA is embedded in the IDI of the destination NSAP Address. The mapping algorithm extracts the SNPA to be used according to the format and encoding rules of ISO8473/Add2. This SNPA extraction algorithm can be used in conjunction with Reachable Address prefixes from the X.121, F.69, E.163, and E.164 addressing subdomains. extractDSP: All, or a suffix, of the SNPA is embedded in the DSP of the destination address. This SNPA extraction algorithm extracts the embedded subnetwork addressing information by performing a logical AND of the isisRASNPAMask object value with the destination address. The part of the SNPA extracted from the destination NSAP is appended to the isisRASNPAPrefix object value to form the next hop subnetwork addressing information.")


class _IsisRAMetric_Type(IsisDefaultMetric):
    """Custom type isisRAMetric based on IsisDefaultMetric"""
    defaultValue = 20


_IsisRAMetric_Type.__name__ = "IsisDefaultMetric"
_IsisRAMetric_Object = MibTableColumn
isisRAMetric = _IsisRAMetric_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 7, 1, 1, 6),
    _IsisRAMetric_Type()
)
isisRAMetric.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisRAMetric.setStatus("current")
if mibBuilder.loadTexts:
    isisRAMetric.setReference("{ISIS.aoi DefaultMetric (99)}")
if mibBuilder.loadTexts:
    isisRAMetric.setDescription("The metric value for reaching the specified prefix over this circuit. This object follows the ManualOrAutomatic behavior.")


class _IsisRAMetricType_Type(IsisMetricType):
    """Custom type isisRAMetricType based on IsisMetricType"""
    defaultValue = 1


_IsisRAMetricType_Type.__name__ = "IsisMetricType"
_IsisRAMetricType_Object = MibTableColumn
isisRAMetricType = _IsisRAMetricType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 7, 1, 1, 7),
    _IsisRAMetricType_Type()
)
isisRAMetricType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisRAMetricType.setStatus("current")
if mibBuilder.loadTexts:
    isisRAMetricType.setReference("{ISIS.aoi DefaultMetricType (103)}")
if mibBuilder.loadTexts:
    isisRAMetricType.setDescription("Indicates whether the metric is internal or external. This object follows the ManualOrAutomatic behavior.")


class _IsisRASNPAAddress_Type(IsisOSINSAddress):
    """Custom type isisRASNPAAddress based on IsisOSINSAddress"""
    defaultHexValue = ""


_IsisRASNPAAddress_Type.__name__ = "IsisOSINSAddress"
_IsisRASNPAAddress_Object = MibTableColumn
isisRASNPAAddress = _IsisRASNPAAddress_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 7, 1, 1, 8),
    _IsisRASNPAAddress_Type()
)
isisRASNPAAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisRASNPAAddress.setStatus("current")
if mibBuilder.loadTexts:
    isisRASNPAAddress.setReference("{ISIS.aoi sNPAAddresses (109)}")
if mibBuilder.loadTexts:
    isisRASNPAAddress.setDescription("The SNPA Address to which a PDU may be forwarded in order to reach a destination that matches the address prefix of the Reachable Address. This object follows the ManualOrAutomatic behavior.")


class _IsisRASNPAMask_Type(IsisOSINSAddress):
    """Custom type isisRASNPAMask based on IsisOSINSAddress"""
    defaultHexValue = "00"


_IsisRASNPAMask_Type.__name__ = "IsisOSINSAddress"
_IsisRASNPAMask_Object = MibTableColumn
isisRASNPAMask = _IsisRASNPAMask_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 7, 1, 1, 9),
    _IsisRASNPAMask_Type()
)
isisRASNPAMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisRASNPAMask.setStatus("current")
if mibBuilder.loadTexts:
    isisRASNPAMask.setReference("{ISIS.aoi sNPAMask (122)}")
if mibBuilder.loadTexts:
    isisRASNPAMask.setDescription("A bit mask with 1 bit indicating the positions in the effective destination address from which embedded SNPA information is to be extracted. For the extraction, the first octet of the isisRASNPAMask object value is aligned with the first octet (AFI) of the NSAP Address. If the isisRASNPAMask object value and NSAP Address are of different lengths, the shorter of the two is logically padded with zeros before performing the extraction. This object follows the ManualOrAutomatic behavior.")


class _IsisRASNPAPrefix_Type(IsisOSINSAddress):
    """Custom type isisRASNPAPrefix based on IsisOSINSAddress"""
    defaultHexValue = "00"


_IsisRASNPAPrefix_Type.__name__ = "IsisOSINSAddress"
_IsisRASNPAPrefix_Object = MibTableColumn
isisRASNPAPrefix = _IsisRASNPAPrefix_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 7, 1, 1, 10),
    _IsisRASNPAPrefix_Type()
)
isisRASNPAPrefix.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisRASNPAPrefix.setStatus("current")
if mibBuilder.loadTexts:
    isisRASNPAPrefix.setReference("{ISIS.aoi sNPAPrefix (123)}")
if mibBuilder.loadTexts:
    isisRASNPAPrefix.setDescription("A fixed SNPA prefix for use when the isisRAMapType is extractDSP. The SNPA Address to use is formed by concatenating the fixed SNPA prefix with a variable SNPA part that is extracted from the effective destination address. For Reachable Address prefixes in which the entire SNPA is embedded in the DSP, the SNPA Prefix shall be null. This object follows the ManualOrAutomatic behavior.")


class _IsisRAType_Type(Integer32):
    """Custom type isisRAType based on Integer32"""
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


_IsisRAType_Type.__name__ = "Integer32"
_IsisRAType_Object = MibTableColumn
isisRAType = _IsisRAType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 7, 1, 1, 11),
    _IsisRAType_Type()
)
isisRAType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisRAType.setStatus("current")
if mibBuilder.loadTexts:
    isisRAType.setDescription("The type of Reachable address. Those of type manual are created by the network manager. Those of type automatic are created through propagation of routing information from another routing protocol (e.g., IDRP). ")
_IsisIPReachAddr_ObjectIdentity = ObjectIdentity
isisIPReachAddr = _IsisIPReachAddr_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 1, 8)
)
_IsisIPRATable_Object = MibTable
isisIPRATable = _IsisIPRATable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1)
)
if mibBuilder.loadTexts:
    isisIPRATable.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRATable.setDescription("The table of IP Reachable Addresses to networks, subnetworks, or hosts either manually configured or learned from another protocol.")
_IsisIPRAEntry_Object = MibTableRow
isisIPRAEntry = _IsisIPRAEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1)
)
isisIPRAEntry.setIndexNames(
    (0, "ISIS-MIB", "isisSysLevelIndex"),
    (0, "ISIS-MIB", "isisIPRADestType"),
    (0, "ISIS-MIB", "isisIPRADest"),
    (0, "ISIS-MIB", "isisIPRADestPrefixLen"),
    (0, "ISIS-MIB", "isisIPRANextHopIndex"),
)
if mibBuilder.loadTexts:
    isisIPRAEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRAEntry.setDescription("Each entry defines an IP Reachable Address to a network, subnetwork, or host. Each IP Reachable Address may have multiple entries in the table, one for each equal cost path to the reachable address. Dynamically created rows MUST survive an agent reboot. Implementers need to be aware that if the total number of elements (octets or sub-identifiers) in isisIPRADestr, isisIPRADestPrefixLen, and isisIPRANextHopIndex is too great, then OIDs of column instances in this table will have more than 128 subidentifiers and cannot be accessed using SNMPv1, SNMPv2c, or SNMPv3.")
_IsisIPRADestType_Type = InetAddressType
_IsisIPRADestType_Object = MibTableColumn
isisIPRADestType = _IsisIPRADestType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1, 1),
    _IsisIPRADestType_Type()
)
isisIPRADestType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisIPRADestType.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRADestType.setDescription("The type of this IP Reachable Address.")
_IsisIPRADest_Type = InetAddress
_IsisIPRADest_Object = MibTableColumn
isisIPRADest = _IsisIPRADest_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1, 2),
    _IsisIPRADest_Type()
)
isisIPRADest.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisIPRADest.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRADest.setDescription("The destination of this IP Reachable Address. This is a network address, subnetwork address, or host address. The type of this address is determined by the value of the isisIPRADestType object.")
_IsisIPRADestPrefixLen_Type = InetAddressPrefixLength
_IsisIPRADestPrefixLen_Object = MibTableColumn
isisIPRADestPrefixLen = _IsisIPRADestPrefixLen_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1, 3),
    _IsisIPRADestPrefixLen_Type()
)
isisIPRADestPrefixLen.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisIPRADestPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRADestPrefixLen.setDescription("The length of the IP Netmask for Reachability Address. The values for the index objects isisIPRADest and isisIPRADestPrefixLen must be consistent. When the value of isisIPRADest (excluding the zone index, if one is present) is x, then the bitwise logical-AND of x with the value of the mask formed from the corresponding index object isisIPRADestPrefixLen MUST be equal to x. If not, then the index pair is not consistent, and an inconsistentName error must be returned on SET or CREATE requests.")


class _IsisIPRANextHopIndex_Type(Unsigned32):
    """Custom type isisIPRANextHopIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_IsisIPRANextHopIndex_Type.__name__ = "Unsigned32"
_IsisIPRANextHopIndex_Object = MibTableColumn
isisIPRANextHopIndex = _IsisIPRANextHopIndex_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1, 4),
    _IsisIPRANextHopIndex_Type()
)
isisIPRANextHopIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisIPRANextHopIndex.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRANextHopIndex.setDescription("Index of next hop. Used when there are multiple Equal Cost Multipath alternatives for the same destination.")
_IsisIPRANextHopType_Type = InetAddressType
_IsisIPRANextHopType_Object = MibTableColumn
isisIPRANextHopType = _IsisIPRANextHopType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1, 5),
    _IsisIPRANextHopType_Type()
)
isisIPRANextHopType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisIPRANextHopType.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRANextHopType.setDescription("The type of the IP next hop address.")
_IsisIPRANextHop_Type = InetAddress
_IsisIPRANextHop_Object = MibTableColumn
isisIPRANextHop = _IsisIPRANextHop_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1, 6),
    _IsisIPRANextHop_Type()
)
isisIPRANextHop.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisIPRANextHop.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRANextHop.setDescription("The IP next hop to this destination. The type of this address is determined by the value of the isisIPRANextHopType object.")


class _IsisIPRAType_Type(Integer32):
    """Custom type isisIPRAType based on Integer32"""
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


_IsisIPRAType_Type.__name__ = "Integer32"
_IsisIPRAType_Object = MibTableColumn
isisIPRAType = _IsisIPRAType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1, 7),
    _IsisIPRAType_Type()
)
isisIPRAType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisIPRAType.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRAType.setDescription("The type of this IP Reachable Address. Those of type manual are created by the network manager. Those of type automatic are created through propagation of routing information from another routing protocol. This object follows the ManualOrAutomatic behavior.")
_IsisIPRAExistState_Type = RowStatus
_IsisIPRAExistState_Object = MibTableColumn
isisIPRAExistState = _IsisIPRAExistState_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1, 8),
    _IsisIPRAExistState_Type()
)
isisIPRAExistState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisIPRAExistState.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRAExistState.setDescription("The state of this IP Reachable Address. This object follows the ExistenceState and ManualOrAutomatic behaviors. Support for 'createAndWait' and 'notInService' is not required. A row entry cannot be modified when the value of this object is 'active'.")


class _IsisIPRAAdminState_Type(IsisAdminState):
    """Custom type isisIPRAAdminState based on IsisAdminState"""
    defaultValue = 2


_IsisIPRAAdminState_Type.__name__ = "IsisAdminState"
_IsisIPRAAdminState_Object = MibTableColumn
isisIPRAAdminState = _IsisIPRAAdminState_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1, 9),
    _IsisIPRAAdminState_Type()
)
isisIPRAAdminState.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisIPRAAdminState.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRAAdminState.setDescription("The administrative state of the IP Reachable Address. This object follows the IsisAdminState and ManualOrAutomatic behaviors.")


class _IsisIPRAMetric_Type(IsisDefaultMetric):
    """Custom type isisIPRAMetric based on IsisDefaultMetric"""
    defaultValue = 10


_IsisIPRAMetric_Type.__name__ = "IsisDefaultMetric"
_IsisIPRAMetric_Object = MibTableColumn
isisIPRAMetric = _IsisIPRAMetric_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1, 10),
    _IsisIPRAMetric_Type()
)
isisIPRAMetric.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisIPRAMetric.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRAMetric.setDescription("The metric value for reaching the specified destination over this circuit. This object follows the ManualOrAutomatic behavior.")


class _IsisIPRAMetricType_Type(IsisMetricType):
    """Custom type isisIPRAMetricType based on IsisMetricType"""
    defaultValue = 1


_IsisIPRAMetricType_Type.__name__ = "IsisMetricType"
_IsisIPRAMetricType_Object = MibTableColumn
isisIPRAMetricType = _IsisIPRAMetricType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1, 11),
    _IsisIPRAMetricType_Type()
)
isisIPRAMetricType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisIPRAMetricType.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRAMetricType.setDescription("Indicates whether the metric is internal or external. This object follows the ManualOrAutomatic behavior.")


class _IsisIPRAFullMetric_Type(IsisFullMetric):
    """Custom type isisIPRAFullMetric based on IsisFullMetric"""
    defaultValue = 10


_IsisIPRAFullMetric_Type.__name__ = "IsisFullMetric"
_IsisIPRAFullMetric_Object = MibTableColumn
isisIPRAFullMetric = _IsisIPRAFullMetric_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1, 12),
    _IsisIPRAFullMetric_Type()
)
isisIPRAFullMetric.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisIPRAFullMetric.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRAFullMetric.setDescription("The wide metric value for reaching the specified destination over this circuit. This object follows the ManualOrAutomatic behavior.")


class _IsisIPRASNPAAddress_Type(IsisOSINSAddress):
    """Custom type isisIPRASNPAAddress based on IsisOSINSAddress"""
    defaultHexValue = ""


_IsisIPRASNPAAddress_Type.__name__ = "IsisOSINSAddress"
_IsisIPRASNPAAddress_Object = MibTableColumn
isisIPRASNPAAddress = _IsisIPRASNPAAddress_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1, 13),
    _IsisIPRASNPAAddress_Type()
)
isisIPRASNPAAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    isisIPRASNPAAddress.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRASNPAAddress.setDescription("The SNPA Address to which a PDU may be forwarded in order to reach a destination that matches this IP Reachable Address. This object follows the ManualOrAutomatic behavior.")


class _IsisIPRASourceType_Type(Integer32):
    """Custom type isisIPRASourceType based on Integer32"""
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


_IsisIPRASourceType_Type.__name__ = "Integer32"
_IsisIPRASourceType_Object = MibTableColumn
isisIPRASourceType = _IsisIPRASourceType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 8, 1, 1, 14),
    _IsisIPRASourceType_Type()
)
isisIPRASourceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisIPRASourceType.setStatus("current")
if mibBuilder.loadTexts:
    isisIPRASourceType.setDescription("The origin of this route.")
_IsisLSPDataBase_ObjectIdentity = ObjectIdentity
isisLSPDataBase = _IsisLSPDataBase_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 1, 9)
)
_IsisLSPSummaryTable_Object = MibTable
isisLSPSummaryTable = _IsisLSPSummaryTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 1)
)
if mibBuilder.loadTexts:
    isisLSPSummaryTable.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPSummaryTable.setDescription("The table of LSP Headers.")
_IsisLSPSummaryEntry_Object = MibTableRow
isisLSPSummaryEntry = _IsisLSPSummaryEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 1, 1)
)
isisLSPSummaryEntry.setIndexNames(
    (0, "ISIS-MIB", "isisLSPLevel"),
    (0, "ISIS-MIB", "isisLSPID"),
)
if mibBuilder.loadTexts:
    isisLSPSummaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPSummaryEntry.setDescription("Each entry provides a summary describing an LSP currently stored in the system. Dynamically learned rows will not survive an agent reboot.")
_IsisLSPLevel_Type = IsisISLevel
_IsisLSPLevel_Object = MibTableColumn
isisLSPLevel = _IsisLSPLevel_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 1, 1, 1),
    _IsisLSPLevel_Type()
)
isisLSPLevel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisLSPLevel.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPLevel.setDescription("At which level does this LSP appear?")
_IsisLSPID_Type = IsisLinkStatePDUID
_IsisLSPID_Object = MibTableColumn
isisLSPID = _IsisLSPID_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 1, 1, 2),
    _IsisLSPID_Type()
)
isisLSPID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisLSPID.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPID.setDescription("The 8-byte LSP ID for this Link State PDU.")
_IsisLSPSeq_Type = Unsigned32
_IsisLSPSeq_Object = MibTableColumn
isisLSPSeq = _IsisLSPSeq_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 1, 1, 3),
    _IsisLSPSeq_Type()
)
isisLSPSeq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisLSPSeq.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPSeq.setDescription("The sequence number for this LSP.")
_IsisLSPZeroLife_Type = TruthValue
_IsisLSPZeroLife_Object = MibTableColumn
isisLSPZeroLife = _IsisLSPZeroLife_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 1, 1, 4),
    _IsisLSPZeroLife_Type()
)
isisLSPZeroLife.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisLSPZeroLife.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPZeroLife.setDescription("Is this LSP being purged by this system?")
_IsisLSPChecksum_Type = IsisUnsigned16TC
_IsisLSPChecksum_Object = MibTableColumn
isisLSPChecksum = _IsisLSPChecksum_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 1, 1, 5),
    _IsisLSPChecksum_Type()
)
isisLSPChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisLSPChecksum.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPChecksum.setDescription("The 16-bit Fletcher Checksum for this LSP.")
_IsisLSPLifetimeRemain_Type = IsisUnsigned16TC
_IsisLSPLifetimeRemain_Object = MibTableColumn
isisLSPLifetimeRemain = _IsisLSPLifetimeRemain_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 1, 1, 6),
    _IsisLSPLifetimeRemain_Type()
)
isisLSPLifetimeRemain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisLSPLifetimeRemain.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPLifetimeRemain.setUnits("seconds")
if mibBuilder.loadTexts:
    isisLSPLifetimeRemain.setDescription("The remaining lifetime, in seconds, for this LSP.")
_IsisLSPPDULength_Type = IsisUnsigned16TC
_IsisLSPPDULength_Object = MibTableColumn
isisLSPPDULength = _IsisLSPPDULength_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 1, 1, 7),
    _IsisLSPPDULength_Type()
)
isisLSPPDULength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisLSPPDULength.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPPDULength.setDescription("The length of this LSP.")
_IsisLSPAttributes_Type = IsisUnsigned8TC
_IsisLSPAttributes_Object = MibTableColumn
isisLSPAttributes = _IsisLSPAttributes_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 1, 1, 8),
    _IsisLSPAttributes_Type()
)
isisLSPAttributes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisLSPAttributes.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPAttributes.setDescription("Flags carried by the LSP.")
_IsisLSPTLVTable_Object = MibTable
isisLSPTLVTable = _IsisLSPTLVTable_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 2)
)
if mibBuilder.loadTexts:
    isisLSPTLVTable.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPTLVTable.setDescription("The table of LSPs in the database.")
_IsisLSPTLVEntry_Object = MibTableRow
isisLSPTLVEntry = _IsisLSPTLVEntry_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 2, 1)
)
isisLSPTLVEntry.setIndexNames(
    (0, "ISIS-MIB", "isisLSPLevel"),
    (0, "ISIS-MIB", "isisLSPID"),
    (0, "ISIS-MIB", "isisLSPTLVIndex"),
)
if mibBuilder.loadTexts:
    isisLSPTLVEntry.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPTLVEntry.setDescription("Each entry describes a TLV within an LSP currently stored in the system. Dynamically learned rows will not survive an agent reboot.")


class _IsisLSPTLVIndex_Type(Unsigned32):
    """Custom type isisLSPTLVIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_IsisLSPTLVIndex_Type.__name__ = "Unsigned32"
_IsisLSPTLVIndex_Object = MibTableColumn
isisLSPTLVIndex = _IsisLSPTLVIndex_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 2, 1, 1),
    _IsisLSPTLVIndex_Type()
)
isisLSPTLVIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    isisLSPTLVIndex.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPTLVIndex.setDescription("The index of this TLV in the LSP. The first TLV has index 1, and the Nth TLV has an index of N.")
_IsisLSPTLVSeq_Type = Unsigned32
_IsisLSPTLVSeq_Object = MibTableColumn
isisLSPTLVSeq = _IsisLSPTLVSeq_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 2, 1, 2),
    _IsisLSPTLVSeq_Type()
)
isisLSPTLVSeq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisLSPTLVSeq.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPTLVSeq.setDescription("The sequence number for this LSP.")
_IsisLSPTLVChecksum_Type = IsisUnsigned16TC
_IsisLSPTLVChecksum_Object = MibTableColumn
isisLSPTLVChecksum = _IsisLSPTLVChecksum_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 2, 1, 3),
    _IsisLSPTLVChecksum_Type()
)
isisLSPTLVChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisLSPTLVChecksum.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPTLVChecksum.setDescription("The 16-bit Fletcher Checksum for this LSP.")
_IsisLSPTLVType_Type = IsisUnsigned8TC
_IsisLSPTLVType_Object = MibTableColumn
isisLSPTLVType = _IsisLSPTLVType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 2, 1, 4),
    _IsisLSPTLVType_Type()
)
isisLSPTLVType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisLSPTLVType.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPTLVType.setDescription("The type of this TLV.")
_IsisLSPTLVLen_Type = IsisUnsigned8TC
_IsisLSPTLVLen_Object = MibTableColumn
isisLSPTLVLen = _IsisLSPTLVLen_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 2, 1, 5),
    _IsisLSPTLVLen_Type()
)
isisLSPTLVLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisLSPTLVLen.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPTLVLen.setDescription("The length of this TLV.")


class _IsisLSPTLVValue_Type(OctetString):
    """Custom type isisLSPTLVValue based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_IsisLSPTLVValue_Type.__name__ = "OctetString"
_IsisLSPTLVValue_Object = MibTableColumn
isisLSPTLVValue = _IsisLSPTLVValue_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 9, 2, 1, 6),
    _IsisLSPTLVValue_Type()
)
isisLSPTLVValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    isisLSPTLVValue.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPTLVValue.setDescription("The value of this TLV.")
_IsisNotification_ObjectIdentity = ObjectIdentity
isisNotification = _IsisNotification_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 1, 10)
)
_IsisNotificationEntry_ObjectIdentity = ObjectIdentity
isisNotificationEntry = _IsisNotificationEntry_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1)
)
_IsisNotificationSysLevelIndex_Type = IsisLevel
_IsisNotificationSysLevelIndex_Object = MibScalar
isisNotificationSysLevelIndex = _IsisNotificationSysLevelIndex_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 1),
    _IsisNotificationSysLevelIndex_Type()
)
isisNotificationSysLevelIndex.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisNotificationSysLevelIndex.setStatus("current")
if mibBuilder.loadTexts:
    isisNotificationSysLevelIndex.setDescription("The system level for this notification.")


class _IsisNotificationCircIfIndex_Type(Unsigned32):
    """Custom type isisNotificationCircIfIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_IsisNotificationCircIfIndex_Type.__name__ = "Unsigned32"
_IsisNotificationCircIfIndex_Object = MibScalar
isisNotificationCircIfIndex = _IsisNotificationCircIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 2),
    _IsisNotificationCircIfIndex_Type()
)
isisNotificationCircIfIndex.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisNotificationCircIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    isisNotificationCircIfIndex.setDescription("The identifier of this circuit relevant to this notification.")
_IsisPduLspId_Type = IsisLinkStatePDUID
_IsisPduLspId_Object = MibScalar
isisPduLspId = _IsisPduLspId_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 3),
    _IsisPduLspId_Type()
)
isisPduLspId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisPduLspId.setStatus("current")
if mibBuilder.loadTexts:
    isisPduLspId.setDescription("An Octet String that uniquely identifies a Link State PDU.")
_IsisPduFragment_Type = IsisPDUHeader
_IsisPduFragment_Object = MibScalar
isisPduFragment = _IsisPduFragment_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 4),
    _IsisPduFragment_Type()
)
isisPduFragment.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisPduFragment.setStatus("current")
if mibBuilder.loadTexts:
    isisPduFragment.setDescription("Holds up to 64 initial bytes of a PDU that triggered the notification.")
_IsisPduFieldLen_Type = IsisUnsigned8TC
_IsisPduFieldLen_Object = MibScalar
isisPduFieldLen = _IsisPduFieldLen_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 5),
    _IsisPduFieldLen_Type()
)
isisPduFieldLen.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisPduFieldLen.setStatus("current")
if mibBuilder.loadTexts:
    isisPduFieldLen.setDescription("Holds the System ID length reported in PDU we received.")
_IsisPduMaxAreaAddress_Type = IsisUnsigned8TC
_IsisPduMaxAreaAddress_Object = MibScalar
isisPduMaxAreaAddress = _IsisPduMaxAreaAddress_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 6),
    _IsisPduMaxAreaAddress_Type()
)
isisPduMaxAreaAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisPduMaxAreaAddress.setStatus("current")
if mibBuilder.loadTexts:
    isisPduMaxAreaAddress.setDescription("Holds the Max Area Addresses reported in a PDU we received.")
_IsisPduProtocolVersion_Type = IsisUnsigned8TC
_IsisPduProtocolVersion_Object = MibScalar
isisPduProtocolVersion = _IsisPduProtocolVersion_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 7),
    _IsisPduProtocolVersion_Type()
)
isisPduProtocolVersion.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisPduProtocolVersion.setStatus("current")
if mibBuilder.loadTexts:
    isisPduProtocolVersion.setDescription("Holds the Protocol version reported in PDU we received.")


class _IsisPduLspSize_Type(Unsigned32):
    """Custom type isisPduLspSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_IsisPduLspSize_Type.__name__ = "Unsigned32"
_IsisPduLspSize_Object = MibScalar
isisPduLspSize = _IsisPduLspSize_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 8),
    _IsisPduLspSize_Type()
)
isisPduLspSize.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisPduLspSize.setStatus("current")
if mibBuilder.loadTexts:
    isisPduLspSize.setDescription("Holds the size of LSP we received that is too big to forward.")


class _IsisPduOriginatingBufferSize_Type(IsisUnsigned16TC):
    """Custom type isisPduOriginatingBufferSize based on IsisUnsigned16TC"""
    subtypeSpec = IsisUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16000),
    )


_IsisPduOriginatingBufferSize_Type.__name__ = "IsisUnsigned16TC"
_IsisPduOriginatingBufferSize_Object = MibScalar
isisPduOriginatingBufferSize = _IsisPduOriginatingBufferSize_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 9),
    _IsisPduOriginatingBufferSize_Type()
)
isisPduOriginatingBufferSize.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisPduOriginatingBufferSize.setStatus("current")
if mibBuilder.loadTexts:
    isisPduOriginatingBufferSize.setDescription("Holds the size of isisSysLevelOrigLSPBuffSize advertised by the peer in the originatingLSPBufferSize TLV. If the peer does not advertise this TLV, this value is set to 0.")


class _IsisPduBufferSize_Type(IsisUnsigned16TC):
    """Custom type isisPduBufferSize based on IsisUnsigned16TC"""
    subtypeSpec = IsisUnsigned16TC.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16000),
    )


_IsisPduBufferSize_Type.__name__ = "IsisUnsigned16TC"
_IsisPduBufferSize_Object = MibScalar
isisPduBufferSize = _IsisPduBufferSize_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 10),
    _IsisPduBufferSize_Type()
)
isisPduBufferSize.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisPduBufferSize.setStatus("current")
if mibBuilder.loadTexts:
    isisPduBufferSize.setDescription("Holds the size of LSP received from peer.")


class _IsisPduProtocolsSupported_Type(OctetString):
    """Custom type isisPduProtocolsSupported based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_IsisPduProtocolsSupported_Type.__name__ = "OctetString"
_IsisPduProtocolsSupported_Object = MibScalar
isisPduProtocolsSupported = _IsisPduProtocolsSupported_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 11),
    _IsisPduProtocolsSupported_Type()
)
isisPduProtocolsSupported.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisPduProtocolsSupported.setStatus("current")
if mibBuilder.loadTexts:
    isisPduProtocolsSupported.setDescription("The list of protocols supported by an adjacent system. This may be empty.")


class _IsisAdjState_Type(Integer32):
    """Custom type isisAdjState based on Integer32"""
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


_IsisAdjState_Type.__name__ = "Integer32"
_IsisAdjState_Object = MibScalar
isisAdjState = _IsisAdjState_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 12),
    _IsisAdjState_Type()
)
isisAdjState.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisAdjState.setStatus("current")
if mibBuilder.loadTexts:
    isisAdjState.setDescription("The current state of an adjacency.")
_IsisErrorOffset_Type = Unsigned32
_IsisErrorOffset_Object = MibScalar
isisErrorOffset = _IsisErrorOffset_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 13),
    _IsisErrorOffset_Type()
)
isisErrorOffset.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisErrorOffset.setStatus("current")
if mibBuilder.loadTexts:
    isisErrorOffset.setDescription("An offset to a problem in a PDU. If the problem is a malformed TLV, this points to the beginning of the TLV. If the problem is in the header, this points to the byte that is suspicious.")


class _IsisErrorTLVType_Type(Unsigned32):
    """Custom type isisErrorTLVType based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_IsisErrorTLVType_Type.__name__ = "Unsigned32"
_IsisErrorTLVType_Object = MibScalar
isisErrorTLVType = _IsisErrorTLVType_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 14),
    _IsisErrorTLVType_Type()
)
isisErrorTLVType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisErrorTLVType.setStatus("current")
if mibBuilder.loadTexts:
    isisErrorTLVType.setDescription("The type for a malformed TLV.")
_IsisNotificationAreaAddress_Type = IsisOSINSAddress
_IsisNotificationAreaAddress_Object = MibScalar
isisNotificationAreaAddress = _IsisNotificationAreaAddress_Object(
    (1, 3, 6, 1, 2, 1, 138, 1, 10, 1, 15),
    _IsisNotificationAreaAddress_Type()
)
isisNotificationAreaAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    isisNotificationAreaAddress.setStatus("current")
if mibBuilder.loadTexts:
    isisNotificationAreaAddress.setDescription("An Area Address.")
_IsisConformance_ObjectIdentity = ObjectIdentity
isisConformance = _IsisConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 2)
)
_IsisCompliances_ObjectIdentity = ObjectIdentity
isisCompliances = _IsisCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 2, 1)
)
_IsisGroups_ObjectIdentity = ObjectIdentity
isisGroups = _IsisGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 138, 2, 2)
)

# Managed Objects groups

isisSystemGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 138, 2, 2, 1)
)
isisSystemGroup.setObjects(
      *(("ISIS-MIB", "isisSysVersion"),
        ("ISIS-MIB", "isisSysLevelType"),
        ("ISIS-MIB", "isisSysID"),
        ("ISIS-MIB", "isisSysMaxPathSplits"),
        ("ISIS-MIB", "isisSysMaxLSPGenInt"),
        ("ISIS-MIB", "isisSysPollESHelloRate"),
        ("ISIS-MIB", "isisSysWaitTime"),
        ("ISIS-MIB", "isisSysAdminState"),
        ("ISIS-MIB", "isisSysL2toL1Leaking"),
        ("ISIS-MIB", "isisSysMaxAge"),
        ("ISIS-MIB", "isisSysProtSupported"),
        ("ISIS-MIB", "isisSysNotificationEnable"),
        ("ISIS-MIB", "isisManAreaAddrExistState"),
        ("ISIS-MIB", "isisSysLevelOrigLSPBuffSize"),
        ("ISIS-MIB", "isisSysLevelMinLSPGenInt"),
        ("ISIS-MIB", "isisSysLevelState"),
        ("ISIS-MIB", "isisSysLevelSetOverload"),
        ("ISIS-MIB", "isisSysLevelSetOverloadUntil"),
        ("ISIS-MIB", "isisSysLevelMetricStyle"),
        ("ISIS-MIB", "isisSysLevelSPFConsiders"),
        ("ISIS-MIB", "isisSysLevelTEEnabled"),
        ("ISIS-MIB", "isisSysReceiveLSPBufferSize"),
        ("ISIS-MIB", "isisSummAddrExistState"),
        ("ISIS-MIB", "isisSummAddrMetric"),
        ("ISIS-MIB", "isisAreaAddr"),
        ("ISIS-MIB", "isisSummAddrFullMetric"),
        ("ISIS-MIB", "isisRedistributeAddrExistState"),
        ("ISIS-MIB", "isisRouterHostName"),
        ("ISIS-MIB", "isisRouterID"),
        ("ISIS-MIB", "isisSysStatCorrLSPs"),
        ("ISIS-MIB", "isisSysStatLSPDbaseOloads"),
        ("ISIS-MIB", "isisSysStatManAddrDropFromAreas"),
        ("ISIS-MIB", "isisSysStatAttmptToExMaxSeqNums"),
        ("ISIS-MIB", "isisSysStatSeqNumSkips"),
        ("ISIS-MIB", "isisSysStatOwnLSPPurges"),
        ("ISIS-MIB", "isisSysStatIDFieldLenMismatches"),
        ("ISIS-MIB", "isisSysStatPartChanges"),
        ("ISIS-MIB", "isisSysStatSPFRuns"),
        ("ISIS-MIB", "isisSysStatAuthTypeFails"),
        ("ISIS-MIB", "isisSysStatAuthFails"),
        ("ISIS-MIB", "isisSysStatLSPErrors"))
)
if mibBuilder.loadTexts:
    isisSystemGroup.setStatus("current")
if mibBuilder.loadTexts:
    isisSystemGroup.setDescription("The collections of objects used to manage an IS-IS router.")

isisCircuitGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 138, 2, 2, 2)
)
isisCircuitGroup.setObjects(
      *(("ISIS-MIB", "isisNextCircIndex"),
        ("ISIS-MIB", "isisCircAdminState"),
        ("ISIS-MIB", "isisCircExistState"),
        ("ISIS-MIB", "isisCircType"),
        ("ISIS-MIB", "isisCircExtDomain"),
        ("ISIS-MIB", "isisCircLevelType"),
        ("ISIS-MIB", "isisCircAdjChanges"),
        ("ISIS-MIB", "isisCircNumAdj"),
        ("ISIS-MIB", "isisCircInitFails"),
        ("ISIS-MIB", "isisCircRejAdjs"),
        ("ISIS-MIB", "isisCircIDFieldLenMismatches"),
        ("ISIS-MIB", "isisCircMaxAreaAddrMismatches"),
        ("ISIS-MIB", "isisCircAuthTypeFails"),
        ("ISIS-MIB", "isisCircAuthFails"),
        ("ISIS-MIB", "isisCircLANDesISChanges"),
        ("ISIS-MIB", "isisCircPassiveCircuit"),
        ("ISIS-MIB", "isisCircMeshGroupEnabled"),
        ("ISIS-MIB", "isisCircMeshGroup"),
        ("ISIS-MIB", "isisCircSmallHellos"),
        ("ISIS-MIB", "isisCircLastUpTime"),
        ("ISIS-MIB", "isisCirc3WayEnabled"),
        ("ISIS-MIB", "isisCircExtendedCircID"),
        ("ISIS-MIB", "isisCircIfIndex"),
        ("ISIS-MIB", "isisCircLevelMetric"),
        ("ISIS-MIB", "isisCircLevelWideMetric"),
        ("ISIS-MIB", "isisCircLevelISPriority"),
        ("ISIS-MIB", "isisCircLevelIDOctet"),
        ("ISIS-MIB", "isisCircLevelID"),
        ("ISIS-MIB", "isisCircLevelDesIS"),
        ("ISIS-MIB", "isisCircLevelHelloMultiplier"),
        ("ISIS-MIB", "isisCircLevelHelloTimer"),
        ("ISIS-MIB", "isisCircLevelDRHelloTimer"),
        ("ISIS-MIB", "isisCircLevelLSPThrottle"),
        ("ISIS-MIB", "isisCircLevelMinLSPRetransInt"),
        ("ISIS-MIB", "isisCircLevelCSNPInterval"),
        ("ISIS-MIB", "isisCircLevelPartSNPInterval"))
)
if mibBuilder.loadTexts:
    isisCircuitGroup.setStatus("current")
if mibBuilder.loadTexts:
    isisCircuitGroup.setDescription("The collections of objects used to describe an IS-IS Circuit.")

isisISAdjGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 138, 2, 2, 3)
)
isisISAdjGroup.setObjects(
      *(("ISIS-MIB", "isisISAdjState"),
        ("ISIS-MIB", "isisISAdj3WayState"),
        ("ISIS-MIB", "isisISAdjNeighSNPAAddress"),
        ("ISIS-MIB", "isisISAdjNeighSysType"),
        ("ISIS-MIB", "isisISAdjNeighSysID"),
        ("ISIS-MIB", "isisISAdjNbrExtendedCircID"),
        ("ISIS-MIB", "isisISAdjUsage"),
        ("ISIS-MIB", "isisISAdjHoldTimer"),
        ("ISIS-MIB", "isisISAdjNeighPriority"),
        ("ISIS-MIB", "isisISAdjLastUpTime"),
        ("ISIS-MIB", "isisISAdjAreaAddress"),
        ("ISIS-MIB", "isisISAdjIPAddrType"),
        ("ISIS-MIB", "isisISAdjIPAddrAddress"),
        ("ISIS-MIB", "isisISAdjProtSuppProtocol"))
)
if mibBuilder.loadTexts:
    isisISAdjGroup.setStatus("current")
if mibBuilder.loadTexts:
    isisISAdjGroup.setDescription("The collections of objects used to manage an IS-IS Adjacency.")

isisNotificationObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 138, 2, 2, 4)
)
isisNotificationObjectGroup.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduLspId"),
        ("ISIS-MIB", "isisPduFragment"),
        ("ISIS-MIB", "isisPduFieldLen"),
        ("ISIS-MIB", "isisPduMaxAreaAddress"),
        ("ISIS-MIB", "isisPduProtocolVersion"),
        ("ISIS-MIB", "isisPduLspSize"),
        ("ISIS-MIB", "isisPduOriginatingBufferSize"),
        ("ISIS-MIB", "isisPduBufferSize"),
        ("ISIS-MIB", "isisPduProtocolsSupported"),
        ("ISIS-MIB", "isisAdjState"),
        ("ISIS-MIB", "isisErrorOffset"),
        ("ISIS-MIB", "isisErrorTLVType"),
        ("ISIS-MIB", "isisNotificationAreaAddress"))
)
if mibBuilder.loadTexts:
    isisNotificationObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    isisNotificationObjectGroup.setDescription("The objects used to record notification parameters.")

isisISPDUCounterGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 138, 2, 2, 6)
)
isisISPDUCounterGroup.setObjects(
      *(("ISIS-MIB", "isisPacketCountIIHello"),
        ("ISIS-MIB", "isisPacketCountISHello"),
        ("ISIS-MIB", "isisPacketCountESHello"),
        ("ISIS-MIB", "isisPacketCountLSP"),
        ("ISIS-MIB", "isisPacketCountCSNP"),
        ("ISIS-MIB", "isisPacketCountPSNP"),
        ("ISIS-MIB", "isisPacketCountUnknown"))
)
if mibBuilder.loadTexts:
    isisISPDUCounterGroup.setStatus("current")
if mibBuilder.loadTexts:
    isisISPDUCounterGroup.setDescription("The collections of objects used to count protocol PDUs.")

isisRATableGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 138, 2, 2, 7)
)
isisRATableGroup.setObjects(
      *(("ISIS-MIB", "isisRAExistState"),
        ("ISIS-MIB", "isisRAAdminState"),
        ("ISIS-MIB", "isisRAAddrPrefix"),
        ("ISIS-MIB", "isisRAMapType"),
        ("ISIS-MIB", "isisRAMetric"),
        ("ISIS-MIB", "isisRAMetricType"),
        ("ISIS-MIB", "isisRASNPAAddress"),
        ("ISIS-MIB", "isisRASNPAMask"),
        ("ISIS-MIB", "isisRASNPAPrefix"),
        ("ISIS-MIB", "isisRAType"))
)
if mibBuilder.loadTexts:
    isisRATableGroup.setStatus("current")
if mibBuilder.loadTexts:
    isisRATableGroup.setDescription("The collections of objects used to manage the reachable NSAP prefixes.")

isisISIPRADestGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 138, 2, 2, 8)
)
isisISIPRADestGroup.setObjects(
      *(("ISIS-MIB", "isisIPRANextHopType"),
        ("ISIS-MIB", "isisIPRANextHop"),
        ("ISIS-MIB", "isisIPRAType"),
        ("ISIS-MIB", "isisIPRAExistState"),
        ("ISIS-MIB", "isisIPRAAdminState"),
        ("ISIS-MIB", "isisIPRAMetric"),
        ("ISIS-MIB", "isisIPRAFullMetric"),
        ("ISIS-MIB", "isisIPRAMetricType"),
        ("ISIS-MIB", "isisIPRASNPAAddress"),
        ("ISIS-MIB", "isisIPRASourceType"))
)
if mibBuilder.loadTexts:
    isisISIPRADestGroup.setStatus("current")
if mibBuilder.loadTexts:
    isisISIPRADestGroup.setDescription("The collections of objects used to manage configured IP addresses.")

isisLSPGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 138, 2, 2, 9)
)
isisLSPGroup.setObjects(
      *(("ISIS-MIB", "isisLSPSeq"),
        ("ISIS-MIB", "isisLSPZeroLife"),
        ("ISIS-MIB", "isisLSPChecksum"),
        ("ISIS-MIB", "isisLSPLifetimeRemain"),
        ("ISIS-MIB", "isisLSPPDULength"),
        ("ISIS-MIB", "isisLSPAttributes"),
        ("ISIS-MIB", "isisLSPTLVSeq"),
        ("ISIS-MIB", "isisLSPTLVChecksum"),
        ("ISIS-MIB", "isisLSPTLVType"),
        ("ISIS-MIB", "isisLSPTLVLen"),
        ("ISIS-MIB", "isisLSPTLVValue"))
)
if mibBuilder.loadTexts:
    isisLSPGroup.setStatus("current")
if mibBuilder.loadTexts:
    isisLSPGroup.setDescription("The collections of objects used to observe the LSP Database.")


# Notification objects

isisDatabaseOverload = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 1)
)
isisDatabaseOverload.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisSysLevelState"))
)
if mibBuilder.loadTexts:
    isisDatabaseOverload.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisDatabaseOverload.setDescription("This notification is generated when the system enters or leaves the Overload state. The number of times this has been generated and cleared is kept track of by isisSysStatLSPDbaseOloads.")

isisManualAddressDrops = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 2)
)
isisManualAddressDrops.setObjects(
    ("ISIS-MIB", "isisNotificationAreaAddress")
)
if mibBuilder.loadTexts:
    isisManualAddressDrops.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisManualAddressDrops.setDescription("This notification is generated when one of the manual areaAddresses assigned to this system is ignored when computing routes. The object isisNotificationAreaAddress describes the area that has been dropped. The number of times this event has been generated is counted by isisSysStatManAddrDropFromAreas. The agent must throttle the generation of consecutive isisManualAddressDrops notifications so that there is at least a 5-second gap between notifications of this type. When notifications are throttled, they are dropped, not queued for sending at a future time.")

isisCorruptedLSPDetected = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 3)
)
isisCorruptedLSPDetected.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisPduLspId"))
)
if mibBuilder.loadTexts:
    isisCorruptedLSPDetected.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisCorruptedLSPDetected.setDescription("This notification is generated when we find that an LSP that was stored in memory has become corrupted. The number of times this has been generated is counted by isisSysCorrLSPs. We forward an LSP ID. We may have independent knowledge of the ID, but in some implementations there is a chance that the ID itself will be corrupted.")

isisAttemptToExceedMaxSequence = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 4)
)
isisAttemptToExceedMaxSequence.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisPduLspId"))
)
if mibBuilder.loadTexts:
    isisAttemptToExceedMaxSequence.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisAttemptToExceedMaxSequence.setDescription("When the sequence number on an LSP we generate wraps the 32-bit sequence counter, we purge and wait to re-announce this information. This notification describes that event. Since these should not be generated rapidly, we generate an event each time this happens. While the first 6 bytes of the LSPID are ours, the other two contain useful information.")

isisIDLenMismatch = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 5)
)
isisIDLenMismatch.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisPduFieldLen"),
        ("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduFragment"))
)
if mibBuilder.loadTexts:
    isisIDLenMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisIDLenMismatch.setDescription("A notification sent when we receive a PDU with a different value for the System ID Length. This notification includes an index to identify the circuit where we saw the PDU and the header of the PDU, which may help a network manager identify the source of the confusion. The agent must throttle the generation of consecutive isisIDLenMismatch notifications so that there is at least a 5-second gap between notifications of this type. When notifications are throttled, they are dropped, not queued for sending at a future time.")

isisMaxAreaAddressesMismatch = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 6)
)
isisMaxAreaAddressesMismatch.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisPduMaxAreaAddress"),
        ("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduFragment"))
)
if mibBuilder.loadTexts:
    isisMaxAreaAddressesMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisMaxAreaAddressesMismatch.setDescription("A notification sent when we receive a PDU with a different value for the Maximum Area Addresses. This notification includes the header of the packet, which may help a network manager identify the source of the confusion. The agent must throttle the generation of consecutive isisMaxAreaAddressesMismatch notifications so that there is at least a 5-second gap between notifications of this type. When notifications are throttled, they are dropped, not queued for sending at a future time.")

isisOwnLSPPurge = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 7)
)
isisOwnLSPPurge.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduLspId"))
)
if mibBuilder.loadTexts:
    isisOwnLSPPurge.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisOwnLSPPurge.setDescription("A notification sent when we receive a PDU with our systemID and zero age. This notification includes the circuit Index and router ID from the LSP, if available, which may help a network manager identify the source of the confusion.")

isisSequenceNumberSkip = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 8)
)
isisSequenceNumberSkip.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduLspId"))
)
if mibBuilder.loadTexts:
    isisSequenceNumberSkip.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisSequenceNumberSkip.setDescription("When we receive an LSP with our System ID and different contents, we may need to reissue the LSP with a higher sequence number. We send this notification if we need to increase the sequence number by more than one. If two Intermediate Systems are configured with the same System ID, this notification will fire.")

isisAuthenticationTypeFailure = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 9)
)
isisAuthenticationTypeFailure.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduFragment"))
)
if mibBuilder.loadTexts:
    isisAuthenticationTypeFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisAuthenticationTypeFailure.setDescription("A notification sent when we receive a PDU with the wrong authentication type field. This notification includes the header of the packet, which may help a network manager identify the source of the confusion. The agent must throttle the generation of consecutive isisAuthenticationTypeFailure notifications so that there is at least a 5-second gap between notifications of this type. When notifications are throttled, they are dropped, not queued for sending at a future time.")

isisAuthenticationFailure = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 10)
)
isisAuthenticationFailure.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduFragment"))
)
if mibBuilder.loadTexts:
    isisAuthenticationFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisAuthenticationFailure.setDescription("A notification sent when we receive a PDU with an incorrect authentication information field. This notification includes the header of the packet, which may help a network manager identify the source of the confusion. The agent must throttle the generation of consecutive isisAuthenticationFailure notifications so that there is at least a 5-second gap between notifications of this type. When notifications are throttled, they are dropped, not queued for sending at a future time.")

isisVersionSkew = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 11)
)
isisVersionSkew.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduProtocolVersion"),
        ("ISIS-MIB", "isisPduFragment"))
)
if mibBuilder.loadTexts:
    isisVersionSkew.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisVersionSkew.setDescription("A notification sent when we receive a Hello PDU from an IS running a different version of the protocol. This notification includes the header of the packet, which may help a network manager identify the source of the confusion. The agent must throttle the generation of consecutive isisVersionSkew notifications so that there is at least a 5-second gap between notifications of this type. When notifications are throttled, they are dropped, not queued for sending at a future time.")

isisAreaMismatch = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 12)
)
isisAreaMismatch.setObjects(
      *(("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduFragment"))
)
if mibBuilder.loadTexts:
    isisAreaMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisAreaMismatch.setDescription("A notification sent when we receive a Hello PDU from an IS that does not share any area address. This notification includes the header of the packet, which may help a network manager identify the source of the confusion. The agent must throttle the generation of consecutive isisAreaMismatch notifications so that there is at least a 5-second gap between notifications of this type. When notifications are throttled, they are dropped, not queued for sending at a future time.")

isisRejectedAdjacency = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 13)
)
isisRejectedAdjacency.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduFragment"))
)
if mibBuilder.loadTexts:
    isisRejectedAdjacency.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisRejectedAdjacency.setDescription("A notification sent when we receive a Hello PDU from an IS but do not establish an adjacency for some reason. The agent must throttle the generation of consecutive isisRejectedAdjacency notifications so that there is at least a 5-second gap between notifications of this type. When notifications are throttled, they are dropped, not queued for sending at a future time.")

isisLSPTooLargeToPropagate = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 14)
)
isisLSPTooLargeToPropagate.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduLspSize"),
        ("ISIS-MIB", "isisPduLspId"))
)
if mibBuilder.loadTexts:
    isisLSPTooLargeToPropagate.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisLSPTooLargeToPropagate.setDescription("A notification sent when we attempt to propagate an LSP that is larger than the dataLinkBlockSize for the circuit. The agent must throttle the generation of consecutive isisLSPTooLargeToPropagate notifications so that there is at least a 5-second gap between notifications of this type. When notifications are throttled, they are dropped, not queued for sending at a future time.")

isisOrigLSPBuffSizeMismatch = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 15)
)
isisOrigLSPBuffSizeMismatch.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduLspId"),
        ("ISIS-MIB", "isisPduOriginatingBufferSize"),
        ("ISIS-MIB", "isisPduBufferSize"))
)
if mibBuilder.loadTexts:
    isisOrigLSPBuffSizeMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisOrigLSPBuffSizeMismatch.setDescription("A notification sent when a Level 1 LSP or Level 2 LSP is received that is larger than the local value for isisSysLevelOrigLSPBuffSize, or when an LSP is received that contains the supported Buffer Size option and the value in the PDU option field does not match the local value for isisSysLevelOrigLSPBuffSize. We pass up the size from the option field and the size of the LSP when one of them exceeds our configuration. The agent must throttle the generation of consecutive isisOrigLSPBuffSizeMismatch notifications so that there is at least a 5-second gap between notifications of this type. When notifications are throttled, they are dropped, not queued for sending at a future time.")

isisProtocolsSupportedMismatch = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 16)
)
isisProtocolsSupportedMismatch.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduProtocolsSupported"),
        ("ISIS-MIB", "isisPduLspId"),
        ("ISIS-MIB", "isisPduFragment"))
)
if mibBuilder.loadTexts:
    isisProtocolsSupportedMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisProtocolsSupportedMismatch.setDescription("A notification sent when a non-pseudonode segment 0 LSP is received that has no matching protocols supported. This may be because the system does not generate the field, or because there are no common elements. The list of protocols supported should be included in the notification: it may be empty if the TLV is not supported, or if the TLV is empty. The agent must throttle the generation of consecutive isisProtocolsSupportedMismatch notifications so that there is at least a 5-second gap between notifications of this type. When notifications are throttled, they are dropped, not queued for sending at a future time.")

isisAdjacencyChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 17)
)
isisAdjacencyChange.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduLspId"),
        ("ISIS-MIB", "isisAdjState"))
)
if mibBuilder.loadTexts:
    isisAdjacencyChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisAdjacencyChange.setDescription("A notification sent when an adjacency changes state, entering or leaving state up. The first 6 bytes of the isisPduLspId are the SystemID of the adjacent IS. The isisAdjState is the new state of the adjacency.")

isisLSPErrorDetected = NotificationType(
    (1, 3, 6, 1, 2, 1, 138, 0, 18)
)
isisLSPErrorDetected.setObjects(
      *(("ISIS-MIB", "isisNotificationSysLevelIndex"),
        ("ISIS-MIB", "isisPduLspId"),
        ("ISIS-MIB", "isisNotificationCircIfIndex"),
        ("ISIS-MIB", "isisPduFragment"),
        ("ISIS-MIB", "isisErrorOffset"),
        ("ISIS-MIB", "isisErrorTLVType"))
)
if mibBuilder.loadTexts:
    isisLSPErrorDetected.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisLSPErrorDetected.setDescription("This notification is generated when we receive an LSP with a parse error. The isisCircIfIndex holds an index of the circuit on which the PDU arrived. The isisPduFragment holds the start of the LSP, and the isisErrorOffset points to the problem. If the problem is a malformed TLV, isisErrorOffset points to the start of the TLV, and isisErrorTLVType holds the value of the type. If the problem is with the LSP header, isisErrorOffset points to the suspicious byte. The number of such LSPs is accumulated in isisSysStatLSPErrors.")


# Notifications groups

isisNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 138, 2, 2, 5)
)
isisNotificationGroup.setObjects(
      *(("ISIS-MIB", "isisDatabaseOverload"),
        ("ISIS-MIB", "isisManualAddressDrops"),
        ("ISIS-MIB", "isisCorruptedLSPDetected"),
        ("ISIS-MIB", "isisAttemptToExceedMaxSequence"),
        ("ISIS-MIB", "isisIDLenMismatch"),
        ("ISIS-MIB", "isisMaxAreaAddressesMismatch"),
        ("ISIS-MIB", "isisOwnLSPPurge"),
        ("ISIS-MIB", "isisSequenceNumberSkip"),
        ("ISIS-MIB", "isisAuthenticationTypeFailure"),
        ("ISIS-MIB", "isisAuthenticationFailure"),
        ("ISIS-MIB", "isisVersionSkew"),
        ("ISIS-MIB", "isisAreaMismatch"),
        ("ISIS-MIB", "isisRejectedAdjacency"),
        ("ISIS-MIB", "isisLSPTooLargeToPropagate"),
        ("ISIS-MIB", "isisOrigLSPBuffSizeMismatch"),
        ("ISIS-MIB", "isisProtocolsSupportedMismatch"),
        ("ISIS-MIB", "isisAdjacencyChange"),
        ("ISIS-MIB", "isisLSPErrorDetected"))
)
if mibBuilder.loadTexts:
    isisNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisNotificationGroup.setDescription("The collections of notifications sent by an IS.")


# Agent capabilities


# Module compliance

isisCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 138, 2, 1, 1)
)
isisCompliance.setObjects(
      *(("ISIS-MIB", "isisSystemGroup"),
        ("ISIS-MIB", "isisCircuitGroup"),
        ("ISIS-MIB", "isisISAdjGroup"),
        ("ISIS-MIB", "isisNotificationObjectGroup"),
        ("ISIS-MIB", "isisNotificationGroup"))
)
if mibBuilder.loadTexts:
    isisCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisCompliance.setDescription("The compliance statement for agents that support the IS-IS MIB. There are a number of INDEX objects that cannot be represented in the form of OBJECT clauses in SMIv2, but for which there are compliance requirements. Those requirements and similar requirements for related objects are expressed below, in pseudo-OBJECT clause form, in this description: -- OBJECT isisSummAddressType -- SYNTAX InetAddressType { ipv4(1), ipv6(2) } -- -- DESCRIPTION -- The MIB requires support for IPv4 Summary -- Addresses and anticipates the support of -- IPv6 addresses. -- -- -- OBJECT isisRedistributeAddrType -- SYNTAX InetAddressType { ipv4(1), ipv6(2) } -- -- DESCRIPTION -- The MIB requires support for IPv4 -- Redistribution Addresses and anticipates -- the support of IPv6 addresses.")

isisAdvancedCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 138, 2, 1, 2)
)
isisAdvancedCompliance.setObjects(
      *(("ISIS-MIB", "isisSystemGroup"),
        ("ISIS-MIB", "isisCircuitGroup"),
        ("ISIS-MIB", "isisISAdjGroup"),
        ("ISIS-MIB", "isisNotificationObjectGroup"),
        ("ISIS-MIB", "isisNotificationGroup"),
        ("ISIS-MIB", "isisISPDUCounterGroup"),
        ("ISIS-MIB", "isisRATableGroup"),
        ("ISIS-MIB", "isisISIPRADestGroup"),
        ("ISIS-MIB", "isisLSPGroup"))
)
if mibBuilder.loadTexts:
    isisAdvancedCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisAdvancedCompliance.setDescription("The compliance statement for agents that fully support the IS-IS MIB. There are a number of INDEX objects that cannot be represented in the form of OBJECT clauses in SMIv2, but for which there are compliance requirements. Those requirements and similar requirements for related objects are expressed below, in pseudo-OBJECT clause form, in this description: -- OBJECT isisSummAddressType -- SYNTAX InetAddressType { ipv4(1), ipv6(2) } -- -- DESCRIPTION -- The MIB requires support for IPv4 Summary -- Addresses and anticipates the support of -- IPv6 addresses. -- -- -- OBJECT isisRedistributeAddrType -- SYNTAX InetAddressType { ipv4(1), ipv6(2) } -- -- DESCRIPTION -- The MIB requires support for IPv4 -- Redistribution Addresses and anticipates -- the support of IPv6 addresses.")

isisReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 138, 2, 1, 3)
)
isisReadOnlyCompliance.setObjects(
      *(("ISIS-MIB", "isisSystemGroup"),
        ("ISIS-MIB", "isisCircuitGroup"),
        ("ISIS-MIB", "isisISAdjGroup"))
)
if mibBuilder.loadTexts:
    isisReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    isisReadOnlyCompliance.setDescription("When this MIB is implemented without support for read-create (i.e., in read-only mode), the implementation can claim read-only compliance. Such a device can then be monitored but cannot be configured with this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ISIS-MIB",
    **{"IsisOSINSAddress": IsisOSINSAddress,
       "IsisSystemID": IsisSystemID,
       "IsisLinkStatePDUID": IsisLinkStatePDUID,
       "IsisAdminState": IsisAdminState,
       "IsisLSPBuffSize": IsisLSPBuffSize,
       "IsisLevelState": IsisLevelState,
       "IsisSupportedProtocol": IsisSupportedProtocol,
       "IsisDefaultMetric": IsisDefaultMetric,
       "IsisWideMetric": IsisWideMetric,
       "IsisFullMetric": IsisFullMetric,
       "IsisMetricType": IsisMetricType,
       "IsisMetricStyle": IsisMetricStyle,
       "IsisISLevel": IsisISLevel,
       "IsisLevel": IsisLevel,
       "IsisPDUHeader": IsisPDUHeader,
       "IsisCircuitID": IsisCircuitID,
       "IsisISPriority": IsisISPriority,
       "IsisUnsigned16TC": IsisUnsigned16TC,
       "IsisUnsigned8TC": IsisUnsigned8TC,
       "isisMIB": isisMIB,
       "isisNotifications": isisNotifications,
       "isisDatabaseOverload": isisDatabaseOverload,
       "isisManualAddressDrops": isisManualAddressDrops,
       "isisCorruptedLSPDetected": isisCorruptedLSPDetected,
       "isisAttemptToExceedMaxSequence": isisAttemptToExceedMaxSequence,
       "isisIDLenMismatch": isisIDLenMismatch,
       "isisMaxAreaAddressesMismatch": isisMaxAreaAddressesMismatch,
       "isisOwnLSPPurge": isisOwnLSPPurge,
       "isisSequenceNumberSkip": isisSequenceNumberSkip,
       "isisAuthenticationTypeFailure": isisAuthenticationTypeFailure,
       "isisAuthenticationFailure": isisAuthenticationFailure,
       "isisVersionSkew": isisVersionSkew,
       "isisAreaMismatch": isisAreaMismatch,
       "isisRejectedAdjacency": isisRejectedAdjacency,
       "isisLSPTooLargeToPropagate": isisLSPTooLargeToPropagate,
       "isisOrigLSPBuffSizeMismatch": isisOrigLSPBuffSizeMismatch,
       "isisProtocolsSupportedMismatch": isisProtocolsSupportedMismatch,
       "isisAdjacencyChange": isisAdjacencyChange,
       "isisLSPErrorDetected": isisLSPErrorDetected,
       "isisObjects": isisObjects,
       "isisSystem": isisSystem,
       "isisSysObject": isisSysObject,
       "isisSysVersion": isisSysVersion,
       "isisSysLevelType": isisSysLevelType,
       "isisSysID": isisSysID,
       "isisSysMaxPathSplits": isisSysMaxPathSplits,
       "isisSysMaxLSPGenInt": isisSysMaxLSPGenInt,
       "isisSysPollESHelloRate": isisSysPollESHelloRate,
       "isisSysWaitTime": isisSysWaitTime,
       "isisSysAdminState": isisSysAdminState,
       "isisSysL2toL1Leaking": isisSysL2toL1Leaking,
       "isisSysMaxAge": isisSysMaxAge,
       "isisSysReceiveLSPBufferSize": isisSysReceiveLSPBufferSize,
       "isisSysProtSupported": isisSysProtSupported,
       "isisSysNotificationEnable": isisSysNotificationEnable,
       "isisManAreaAddrTable": isisManAreaAddrTable,
       "isisManAreaAddrEntry": isisManAreaAddrEntry,
       "isisManAreaAddr": isisManAreaAddr,
       "isisManAreaAddrExistState": isisManAreaAddrExistState,
       "isisAreaAddrTable": isisAreaAddrTable,
       "isisAreaAddrEntry": isisAreaAddrEntry,
       "isisAreaAddr": isisAreaAddr,
       "isisSummAddrTable": isisSummAddrTable,
       "isisSummAddrEntry": isisSummAddrEntry,
       "isisSummAddressType": isisSummAddressType,
       "isisSummAddress": isisSummAddress,
       "isisSummAddrPrefixLen": isisSummAddrPrefixLen,
       "isisSummAddrExistState": isisSummAddrExistState,
       "isisSummAddrMetric": isisSummAddrMetric,
       "isisSummAddrFullMetric": isisSummAddrFullMetric,
       "isisRedistributeAddrTable": isisRedistributeAddrTable,
       "isisRedistributeAddrEntry": isisRedistributeAddrEntry,
       "isisRedistributeAddrType": isisRedistributeAddrType,
       "isisRedistributeAddrAddress": isisRedistributeAddrAddress,
       "isisRedistributeAddrPrefixLen": isisRedistributeAddrPrefixLen,
       "isisRedistributeAddrExistState": isisRedistributeAddrExistState,
       "isisRouterTable": isisRouterTable,
       "isisRouterEntry": isisRouterEntry,
       "isisRouterSysID": isisRouterSysID,
       "isisRouterLevel": isisRouterLevel,
       "isisRouterHostName": isisRouterHostName,
       "isisRouterID": isisRouterID,
       "isisSysLevel": isisSysLevel,
       "isisSysLevelTable": isisSysLevelTable,
       "isisSysLevelEntry": isisSysLevelEntry,
       "isisSysLevelIndex": isisSysLevelIndex,
       "isisSysLevelOrigLSPBuffSize": isisSysLevelOrigLSPBuffSize,
       "isisSysLevelMinLSPGenInt": isisSysLevelMinLSPGenInt,
       "isisSysLevelState": isisSysLevelState,
       "isisSysLevelSetOverload": isisSysLevelSetOverload,
       "isisSysLevelSetOverloadUntil": isisSysLevelSetOverloadUntil,
       "isisSysLevelMetricStyle": isisSysLevelMetricStyle,
       "isisSysLevelSPFConsiders": isisSysLevelSPFConsiders,
       "isisSysLevelTEEnabled": isisSysLevelTEEnabled,
       "isisCirc": isisCirc,
       "isisNextCircIndex": isisNextCircIndex,
       "isisCircTable": isisCircTable,
       "isisCircEntry": isisCircEntry,
       "isisCircIndex": isisCircIndex,
       "isisCircIfIndex": isisCircIfIndex,
       "isisCircAdminState": isisCircAdminState,
       "isisCircExistState": isisCircExistState,
       "isisCircType": isisCircType,
       "isisCircExtDomain": isisCircExtDomain,
       "isisCircLevelType": isisCircLevelType,
       "isisCircPassiveCircuit": isisCircPassiveCircuit,
       "isisCircMeshGroupEnabled": isisCircMeshGroupEnabled,
       "isisCircMeshGroup": isisCircMeshGroup,
       "isisCircSmallHellos": isisCircSmallHellos,
       "isisCircLastUpTime": isisCircLastUpTime,
       "isisCirc3WayEnabled": isisCirc3WayEnabled,
       "isisCircExtendedCircID": isisCircExtendedCircID,
       "isisCircLevelValues": isisCircLevelValues,
       "isisCircLevelTable": isisCircLevelTable,
       "isisCircLevelEntry": isisCircLevelEntry,
       "isisCircLevelIndex": isisCircLevelIndex,
       "isisCircLevelMetric": isisCircLevelMetric,
       "isisCircLevelWideMetric": isisCircLevelWideMetric,
       "isisCircLevelISPriority": isisCircLevelISPriority,
       "isisCircLevelIDOctet": isisCircLevelIDOctet,
       "isisCircLevelID": isisCircLevelID,
       "isisCircLevelDesIS": isisCircLevelDesIS,
       "isisCircLevelHelloMultiplier": isisCircLevelHelloMultiplier,
       "isisCircLevelHelloTimer": isisCircLevelHelloTimer,
       "isisCircLevelDRHelloTimer": isisCircLevelDRHelloTimer,
       "isisCircLevelLSPThrottle": isisCircLevelLSPThrottle,
       "isisCircLevelMinLSPRetransInt": isisCircLevelMinLSPRetransInt,
       "isisCircLevelCSNPInterval": isisCircLevelCSNPInterval,
       "isisCircLevelPartSNPInterval": isisCircLevelPartSNPInterval,
       "isisCounters": isisCounters,
       "isisSystemCounterTable": isisSystemCounterTable,
       "isisSystemCounterEntry": isisSystemCounterEntry,
       "isisSysStatLevel": isisSysStatLevel,
       "isisSysStatCorrLSPs": isisSysStatCorrLSPs,
       "isisSysStatAuthTypeFails": isisSysStatAuthTypeFails,
       "isisSysStatAuthFails": isisSysStatAuthFails,
       "isisSysStatLSPDbaseOloads": isisSysStatLSPDbaseOloads,
       "isisSysStatManAddrDropFromAreas": isisSysStatManAddrDropFromAreas,
       "isisSysStatAttmptToExMaxSeqNums": isisSysStatAttmptToExMaxSeqNums,
       "isisSysStatSeqNumSkips": isisSysStatSeqNumSkips,
       "isisSysStatOwnLSPPurges": isisSysStatOwnLSPPurges,
       "isisSysStatIDFieldLenMismatches": isisSysStatIDFieldLenMismatches,
       "isisSysStatPartChanges": isisSysStatPartChanges,
       "isisSysStatSPFRuns": isisSysStatSPFRuns,
       "isisSysStatLSPErrors": isisSysStatLSPErrors,
       "isisCircuitCounterTable": isisCircuitCounterTable,
       "isisCircuitCounterEntry": isisCircuitCounterEntry,
       "isisCircuitType": isisCircuitType,
       "isisCircAdjChanges": isisCircAdjChanges,
       "isisCircNumAdj": isisCircNumAdj,
       "isisCircInitFails": isisCircInitFails,
       "isisCircRejAdjs": isisCircRejAdjs,
       "isisCircIDFieldLenMismatches": isisCircIDFieldLenMismatches,
       "isisCircMaxAreaAddrMismatches": isisCircMaxAreaAddrMismatches,
       "isisCircAuthTypeFails": isisCircAuthTypeFails,
       "isisCircAuthFails": isisCircAuthFails,
       "isisCircLANDesISChanges": isisCircLANDesISChanges,
       "isisPacketCounterTable": isisPacketCounterTable,
       "isisPacketCounterEntry": isisPacketCounterEntry,
       "isisPacketCountLevel": isisPacketCountLevel,
       "isisPacketCountDirection": isisPacketCountDirection,
       "isisPacketCountIIHello": isisPacketCountIIHello,
       "isisPacketCountISHello": isisPacketCountISHello,
       "isisPacketCountESHello": isisPacketCountESHello,
       "isisPacketCountLSP": isisPacketCountLSP,
       "isisPacketCountCSNP": isisPacketCountCSNP,
       "isisPacketCountPSNP": isisPacketCountPSNP,
       "isisPacketCountUnknown": isisPacketCountUnknown,
       "isisISAdj": isisISAdj,
       "isisISAdjTable": isisISAdjTable,
       "isisISAdjEntry": isisISAdjEntry,
       "isisISAdjIndex": isisISAdjIndex,
       "isisISAdjState": isisISAdjState,
       "isisISAdj3WayState": isisISAdj3WayState,
       "isisISAdjNeighSNPAAddress": isisISAdjNeighSNPAAddress,
       "isisISAdjNeighSysType": isisISAdjNeighSysType,
       "isisISAdjNeighSysID": isisISAdjNeighSysID,
       "isisISAdjNbrExtendedCircID": isisISAdjNbrExtendedCircID,
       "isisISAdjUsage": isisISAdjUsage,
       "isisISAdjHoldTimer": isisISAdjHoldTimer,
       "isisISAdjNeighPriority": isisISAdjNeighPriority,
       "isisISAdjLastUpTime": isisISAdjLastUpTime,
       "isisISAdjAreaAddrTable": isisISAdjAreaAddrTable,
       "isisISAdjAreaAddrEntry": isisISAdjAreaAddrEntry,
       "isisISAdjAreaAddrIndex": isisISAdjAreaAddrIndex,
       "isisISAdjAreaAddress": isisISAdjAreaAddress,
       "isisISAdjIPAddrTable": isisISAdjIPAddrTable,
       "isisISAdjIPAddrEntry": isisISAdjIPAddrEntry,
       "isisISAdjIPAddrIndex": isisISAdjIPAddrIndex,
       "isisISAdjIPAddrType": isisISAdjIPAddrType,
       "isisISAdjIPAddrAddress": isisISAdjIPAddrAddress,
       "isisISAdjProtSuppTable": isisISAdjProtSuppTable,
       "isisISAdjProtSuppEntry": isisISAdjProtSuppEntry,
       "isisISAdjProtSuppProtocol": isisISAdjProtSuppProtocol,
       "isisReachAddr": isisReachAddr,
       "isisRATable": isisRATable,
       "isisRAEntry": isisRAEntry,
       "isisRAIndex": isisRAIndex,
       "isisRAExistState": isisRAExistState,
       "isisRAAdminState": isisRAAdminState,
       "isisRAAddrPrefix": isisRAAddrPrefix,
       "isisRAMapType": isisRAMapType,
       "isisRAMetric": isisRAMetric,
       "isisRAMetricType": isisRAMetricType,
       "isisRASNPAAddress": isisRASNPAAddress,
       "isisRASNPAMask": isisRASNPAMask,
       "isisRASNPAPrefix": isisRASNPAPrefix,
       "isisRAType": isisRAType,
       "isisIPReachAddr": isisIPReachAddr,
       "isisIPRATable": isisIPRATable,
       "isisIPRAEntry": isisIPRAEntry,
       "isisIPRADestType": isisIPRADestType,
       "isisIPRADest": isisIPRADest,
       "isisIPRADestPrefixLen": isisIPRADestPrefixLen,
       "isisIPRANextHopIndex": isisIPRANextHopIndex,
       "isisIPRANextHopType": isisIPRANextHopType,
       "isisIPRANextHop": isisIPRANextHop,
       "isisIPRAType": isisIPRAType,
       "isisIPRAExistState": isisIPRAExistState,
       "isisIPRAAdminState": isisIPRAAdminState,
       "isisIPRAMetric": isisIPRAMetric,
       "isisIPRAMetricType": isisIPRAMetricType,
       "isisIPRAFullMetric": isisIPRAFullMetric,
       "isisIPRASNPAAddress": isisIPRASNPAAddress,
       "isisIPRASourceType": isisIPRASourceType,
       "isisLSPDataBase": isisLSPDataBase,
       "isisLSPSummaryTable": isisLSPSummaryTable,
       "isisLSPSummaryEntry": isisLSPSummaryEntry,
       "isisLSPLevel": isisLSPLevel,
       "isisLSPID": isisLSPID,
       "isisLSPSeq": isisLSPSeq,
       "isisLSPZeroLife": isisLSPZeroLife,
       "isisLSPChecksum": isisLSPChecksum,
       "isisLSPLifetimeRemain": isisLSPLifetimeRemain,
       "isisLSPPDULength": isisLSPPDULength,
       "isisLSPAttributes": isisLSPAttributes,
       "isisLSPTLVTable": isisLSPTLVTable,
       "isisLSPTLVEntry": isisLSPTLVEntry,
       "isisLSPTLVIndex": isisLSPTLVIndex,
       "isisLSPTLVSeq": isisLSPTLVSeq,
       "isisLSPTLVChecksum": isisLSPTLVChecksum,
       "isisLSPTLVType": isisLSPTLVType,
       "isisLSPTLVLen": isisLSPTLVLen,
       "isisLSPTLVValue": isisLSPTLVValue,
       "isisNotification": isisNotification,
       "isisNotificationEntry": isisNotificationEntry,
       "isisNotificationSysLevelIndex": isisNotificationSysLevelIndex,
       "isisNotificationCircIfIndex": isisNotificationCircIfIndex,
       "isisPduLspId": isisPduLspId,
       "isisPduFragment": isisPduFragment,
       "isisPduFieldLen": isisPduFieldLen,
       "isisPduMaxAreaAddress": isisPduMaxAreaAddress,
       "isisPduProtocolVersion": isisPduProtocolVersion,
       "isisPduLspSize": isisPduLspSize,
       "isisPduOriginatingBufferSize": isisPduOriginatingBufferSize,
       "isisPduBufferSize": isisPduBufferSize,
       "isisPduProtocolsSupported": isisPduProtocolsSupported,
       "isisAdjState": isisAdjState,
       "isisErrorOffset": isisErrorOffset,
       "isisErrorTLVType": isisErrorTLVType,
       "isisNotificationAreaAddress": isisNotificationAreaAddress,
       "isisConformance": isisConformance,
       "isisCompliances": isisCompliances,
       "isisCompliance": isisCompliance,
       "isisAdvancedCompliance": isisAdvancedCompliance,
       "isisReadOnlyCompliance": isisReadOnlyCompliance,
       "isisGroups": isisGroups,
       "isisSystemGroup": isisSystemGroup,
       "isisCircuitGroup": isisCircuitGroup,
       "isisISAdjGroup": isisISAdjGroup,
       "isisNotificationObjectGroup": isisNotificationObjectGroup,
       "isisNotificationGroup": isisNotificationGroup,
       "isisISPDUCounterGroup": isisISPDUCounterGroup,
       "isisRATableGroup": isisRATableGroup,
       "isisISIPRADestGroup": isisISIPRADestGroup,
       "isisLSPGroup": isisLSPGroup}
)
