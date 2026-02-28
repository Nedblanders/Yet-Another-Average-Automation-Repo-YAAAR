# SNMP MIB module (CISCO-IETF-NAT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-NAT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:33:15 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

ciscoIetfNatMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 77)
)
if mibBuilder.loadTexts:
    ciscoIetfNatMIB.setRevisions(
        ("2001-03-01 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIetfNatMIB.setLastUpdated("200103010000Z")
if mibBuilder.loadTexts:
    ciscoIetfNatMIB.setOrganization("Cisco Systems, Inc")
if mibBuilder.loadTexts:
    ciscoIetfNatMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-nat@cisco.com")
if mibBuilder.loadTexts:
    ciscoIetfNatMIB.setDescription("This MIB module defines the generic managed objects for NAT.")


# Types definitions


# TEXTUAL-CONVENTIONS



class NATProtocolType(TextualConvention, Integer32):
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
        *(("other", 1),
          ("icmp", 2),
          ("udp", 3),
          ("tcp", 4))
    )

    if mibBuilder.loadTexts:
        description = "A list of protocols that are affected by NAT. Inclusion of values is not intended to imply that those protocols need be supported."


# MIB Managed Objects in the order of their OIDs

_CiscoNatMIBObjects_ObjectIdentity = ObjectIdentity
ciscoNatMIBObjects = _CiscoNatMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1)
)
_CnatConfig_ObjectIdentity = ObjectIdentity
cnatConfig = _CnatConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1)
)
_CnatConfTable_Object = MibTable
cnatConfTable = _CnatConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cnatConfTable.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfTable.setDescription("This table specifies the configuration attributes for a device supporting NAT function.")
_CnatConfEntry_Object = MibTableRow
cnatConfEntry = _CnatConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 1, 1)
)
cnatConfEntry.setIndexNames(
    (1, "CISCO-IETF-NAT-MIB", "cnatConfName"),
)
if mibBuilder.loadTexts:
    cnatConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfEntry.setDescription("Each entry in the cnatConfTable holds a set of configuration parameters associated with an instance of NAT. Entries in the cnatConfTable are created and deleted using the cnatConfStatus object.")


class _CnatConfName_Type(SnmpAdminString):
    """Custom type cnatConfName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CnatConfName_Type.__name__ = "SnmpAdminString"
_CnatConfName_Object = MibTableColumn
cnatConfName = _CnatConfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 1, 1, 1),
    _CnatConfName_Type()
)
cnatConfName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnatConfName.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfName.setDescription("The locally arbitrary, but unique identifier associated with this cnatConfEntry.")


class _CnatConfServiceType_Type(Integer32):
    """Custom type cnatConfServiceType based on Integer32"""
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
        *(("basicNat", 1),
          ("napt", 2),
          ("bidirectionalNat", 3),
          ("twiceNat", 4),
          ("multihomedNat", 5))
    )


_CnatConfServiceType_Type.__name__ = "Integer32"
_CnatConfServiceType_Object = MibTableColumn
cnatConfServiceType = _CnatConfServiceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 1, 1, 2),
    _CnatConfServiceType_Type()
)
cnatConfServiceType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfServiceType.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfServiceType.setDescription("An indication of the direction in which new sessions are permitted and the extent of translation done within the IP and transport headers.")


class _CnatConfTimeoutIcmpIdle_Type(Integer32):
    """Custom type cnatConfTimeoutIcmpIdle based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CnatConfTimeoutIcmpIdle_Type.__name__ = "Integer32"
_CnatConfTimeoutIcmpIdle_Object = MibTableColumn
cnatConfTimeoutIcmpIdle = _CnatConfTimeoutIcmpIdle_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 1, 1, 3),
    _CnatConfTimeoutIcmpIdle_Type()
)
cnatConfTimeoutIcmpIdle.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfTimeoutIcmpIdle.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfTimeoutIcmpIdle.setUnits("seconds")
if mibBuilder.loadTexts:
    cnatConfTimeoutIcmpIdle.setDescription("The interval of time for which an ICMP protocol session, associated with this configuration, is allowed to remain valid without any activity.")


class _CnatConfTimeoutUdpIdle_Type(Integer32):
    """Custom type cnatConfTimeoutUdpIdle based on Integer32"""
    defaultValue = 300

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CnatConfTimeoutUdpIdle_Type.__name__ = "Integer32"
_CnatConfTimeoutUdpIdle_Object = MibTableColumn
cnatConfTimeoutUdpIdle = _CnatConfTimeoutUdpIdle_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 1, 1, 4),
    _CnatConfTimeoutUdpIdle_Type()
)
cnatConfTimeoutUdpIdle.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfTimeoutUdpIdle.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfTimeoutUdpIdle.setUnits("seconds")
if mibBuilder.loadTexts:
    cnatConfTimeoutUdpIdle.setDescription("The interval of time for which a UDP protocol session, associated with this configuration, is allowed to remain valid without any activity.")


class _CnatConfTimeoutTcpIdle_Type(Integer32):
    """Custom type cnatConfTimeoutTcpIdle based on Integer32"""
    defaultValue = 86400

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CnatConfTimeoutTcpIdle_Type.__name__ = "Integer32"
_CnatConfTimeoutTcpIdle_Object = MibTableColumn
cnatConfTimeoutTcpIdle = _CnatConfTimeoutTcpIdle_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 1, 1, 5),
    _CnatConfTimeoutTcpIdle_Type()
)
cnatConfTimeoutTcpIdle.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfTimeoutTcpIdle.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfTimeoutTcpIdle.setUnits("seconds")
if mibBuilder.loadTexts:
    cnatConfTimeoutTcpIdle.setDescription("The interval of time for which a TCP protocol session, associated with this configuration, is allowed to remain valid without any activity. This timeout value applies to a TCP session during its data transfer phase.")


class _CnatConfTimeoutTcpNeg_Type(Integer32):
    """Custom type cnatConfTimeoutTcpNeg based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CnatConfTimeoutTcpNeg_Type.__name__ = "Integer32"
_CnatConfTimeoutTcpNeg_Object = MibTableColumn
cnatConfTimeoutTcpNeg = _CnatConfTimeoutTcpNeg_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 1, 1, 6),
    _CnatConfTimeoutTcpNeg_Type()
)
cnatConfTimeoutTcpNeg.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfTimeoutTcpNeg.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfTimeoutTcpNeg.setUnits("seconds")
if mibBuilder.loadTexts:
    cnatConfTimeoutTcpNeg.setDescription("The interval of time for which a TCP protocol session, associated with this configuration, is allowed to remain valid without any activity. This timeout value applies to a TCP session during its establishment and termination phases.")


class _CnatConfTimeoutOther_Type(Integer32):
    """Custom type cnatConfTimeoutOther based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CnatConfTimeoutOther_Type.__name__ = "Integer32"
_CnatConfTimeoutOther_Object = MibTableColumn
cnatConfTimeoutOther = _CnatConfTimeoutOther_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 1, 1, 7),
    _CnatConfTimeoutOther_Type()
)
cnatConfTimeoutOther.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfTimeoutOther.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfTimeoutOther.setUnits("seconds")
if mibBuilder.loadTexts:
    cnatConfTimeoutOther.setDescription("The interval of time for which a protocol session other than ICMP, UDP and TCP, associated with this configuration, is allowed to remain valid, without any activity.")


class _CnatConfMaxBindLeaseTime_Type(Integer32):
    """Custom type cnatConfMaxBindLeaseTime based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CnatConfMaxBindLeaseTime_Type.__name__ = "Integer32"
_CnatConfMaxBindLeaseTime_Object = MibTableColumn
cnatConfMaxBindLeaseTime = _CnatConfMaxBindLeaseTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 1, 1, 8),
    _CnatConfMaxBindLeaseTime_Type()
)
cnatConfMaxBindLeaseTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfMaxBindLeaseTime.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfMaxBindLeaseTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cnatConfMaxBindLeaseTime.setDescription("The maximum lease time for the BIND, associated with this configuration. Unless the lease time is renewed, a BIND will not be valid past the lease time. As a special case, a value of 0 may be assumed to indicate no lease time limit. Typically, this attribute is of relevance only in conjunction with Realm-Specific-IP (RSIP) operation.")


class _CnatConfMaxBindIdleTime_Type(Integer32):
    """Custom type cnatConfMaxBindIdleTime based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CnatConfMaxBindIdleTime_Type.__name__ = "Integer32"
_CnatConfMaxBindIdleTime_Object = MibTableColumn
cnatConfMaxBindIdleTime = _CnatConfMaxBindIdleTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 1, 1, 9),
    _CnatConfMaxBindIdleTime_Type()
)
cnatConfMaxBindIdleTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfMaxBindIdleTime.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfMaxBindIdleTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cnatConfMaxBindIdleTime.setDescription("The maximum time, associated with this configuration, to allow a dynamic BIND to remain valid with no NAT session hanging off this BIND. By default for NATIVE NAT maximum Idle time is 0. External agents could control this parameter differently. Static Binds and lease time limited BINDs are not affected by this parameter.")


class _CnatConfStorageType_Type(StorageType):
    """Custom type cnatConfStorageType based on StorageType"""
    defaultValue = 3


_CnatConfStorageType_Type.__name__ = "StorageType"
_CnatConfStorageType_Object = MibTableColumn
cnatConfStorageType = _CnatConfStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 1, 1, 10),
    _CnatConfStorageType_Type()
)
cnatConfStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    cnatConfStorageType.setDescription("The storage type for this conceptual row.")
_CnatConfStatus_Type = RowStatus
_CnatConfStatus_Object = MibTableColumn
cnatConfStatus = _CnatConfStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 1, 1, 11),
    _CnatConfStatus_Type()
)
cnatConfStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStatus.setDescription("The status of this conceptual row.")
_CnatConfStaticAddrMapTable_Object = MibTable
cnatConfStaticAddrMapTable = _CnatConfStaticAddrMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cnatConfStaticAddrMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticAddrMapTable.setDescription("This table lists configuration for static NAT entries. This table has an expansion dependent relationship on the cnatConfTable. When an SNMP entity deletes a conceptual row from the cnatConfTable, then the corresponding entries are deleted from cnatConfStaticAddrMapTable.")
_CnatConfStaticAddrMapEntry_Object = MibTableRow
cnatConfStaticAddrMapEntry = _CnatConfStaticAddrMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2, 1)
)
cnatConfStaticAddrMapEntry.setIndexNames(
    (0, "CISCO-IETF-NAT-MIB", "cnatConfName"),
    (0, "CISCO-IETF-NAT-MIB", "cnatConfStaticAddrMapName"),
)
if mibBuilder.loadTexts:
    cnatConfStaticAddrMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticAddrMapEntry.setDescription("A description of a static NAT entry. This entry contributes to the static NAT table of the device.")


class _CnatConfStaticAddrMapName_Type(SnmpAdminString):
    """Custom type cnatConfStaticAddrMapName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CnatConfStaticAddrMapName_Type.__name__ = "SnmpAdminString"
_CnatConfStaticAddrMapName_Object = MibTableColumn
cnatConfStaticAddrMapName = _CnatConfStaticAddrMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2, 1, 1),
    _CnatConfStaticAddrMapName_Type()
)
cnatConfStaticAddrMapName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnatConfStaticAddrMapName.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticAddrMapName.setDescription("An arbitrary, but unique identifier associated with this cnatConfStaticAddrMapEntry. The value of this object is unique across both the static address map and the dynamic address map tables.")


class _CnatConfStaticAddrMapType_Type(Integer32):
    """Custom type cnatConfStaticAddrMapType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("inbound", 1),
          ("outbound", 2),
          ("both", 3))
    )


_CnatConfStaticAddrMapType_Type.__name__ = "Integer32"
_CnatConfStaticAddrMapType_Object = MibTableColumn
cnatConfStaticAddrMapType = _CnatConfStaticAddrMapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2, 1, 2),
    _CnatConfStaticAddrMapType_Type()
)
cnatConfStaticAddrMapType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfStaticAddrMapType.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticAddrMapType.setDescription("Address (and Transport-ID) maps may be defined for both inbound and outbound direction. Outbound address map refers to mapping a selected set of addresses from private realm to a selected set of addresses in external realm; whereas inbound address map refers to mapping a set of addresses from the external realm to private realm.")
_CnatConfStaticLocalAddrFrom_Type = IpAddress
_CnatConfStaticLocalAddrFrom_Object = MibTableColumn
cnatConfStaticLocalAddrFrom = _CnatConfStaticLocalAddrFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2, 1, 3),
    _CnatConfStaticLocalAddrFrom_Type()
)
cnatConfStaticLocalAddrFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfStaticLocalAddrFrom.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticLocalAddrFrom.setDescription("This object specifies the first IP address of the range of IP addresses mapped by this translation entry.")
_CnatConfStaticLocalAddrTo_Type = IpAddress
_CnatConfStaticLocalAddrTo_Object = MibTableColumn
cnatConfStaticLocalAddrTo = _CnatConfStaticLocalAddrTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2, 1, 4),
    _CnatConfStaticLocalAddrTo_Type()
)
cnatConfStaticLocalAddrTo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfStaticLocalAddrTo.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticLocalAddrTo.setDescription("This object specifies the last IP address of the range of IP addresses mapped by this translation entry. If only a single address being mapped, the value of this object is equal to the value of cnatConfStaticLocalAddrFrom. The number addresses in the range defined by cnatConfStaticLocalAddrFrom and cnatConfStaticLocalAddrTo should be equal to the number of addresses in the range defined by cnatConfStaticGlobalAddrFrom and cnatConfStaticGlobalAddrTo.")


class _CnatConfStaticLocalPortFrom_Type(Integer32):
    """Custom type cnatConfStaticLocalPortFrom based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CnatConfStaticLocalPortFrom_Type.__name__ = "Integer32"
_CnatConfStaticLocalPortFrom_Object = MibTableColumn
cnatConfStaticLocalPortFrom = _CnatConfStaticLocalPortFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2, 1, 5),
    _CnatConfStaticLocalPortFrom_Type()
)
cnatConfStaticLocalPortFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfStaticLocalPortFrom.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticLocalPortFrom.setDescription("If this conceptual row describes a basic NAT, then the value of this object is '0'. If this conceptual row describes NAPT, then the value of this object specifies the first port number in the range of ports being mapped. If the translation specifies a single port, then the value of this object is equal to the value of cnatConfStaticLocalPortTo.")


class _CnatConfStaticLocalPortTo_Type(Integer32):
    """Custom type cnatConfStaticLocalPortTo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CnatConfStaticLocalPortTo_Type.__name__ = "Integer32"
_CnatConfStaticLocalPortTo_Object = MibTableColumn
cnatConfStaticLocalPortTo = _CnatConfStaticLocalPortTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2, 1, 6),
    _CnatConfStaticLocalPortTo_Type()
)
cnatConfStaticLocalPortTo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfStaticLocalPortTo.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticLocalPortTo.setDescription("If this conceptual row describes a basic NAT, then the value of this object is '0'. If this conceptual row describes NAPT, then the value of this object specifies the last port number in the range of ports being mapped. If the translation specifies a single port, then the value of this object is equal to the value of cnatConfStaticLocalPortFrom.")
_CnatConfStaticGlobalAddrFrom_Type = IpAddress
_CnatConfStaticGlobalAddrFrom_Object = MibTableColumn
cnatConfStaticGlobalAddrFrom = _CnatConfStaticGlobalAddrFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2, 1, 7),
    _CnatConfStaticGlobalAddrFrom_Type()
)
cnatConfStaticGlobalAddrFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfStaticGlobalAddrFrom.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticGlobalAddrFrom.setDescription("This object specifies the first IP address of the range of IP addresses being mapped to.")
_CnatConfStaticGlobalAddrTo_Type = IpAddress
_CnatConfStaticGlobalAddrTo_Object = MibTableColumn
cnatConfStaticGlobalAddrTo = _CnatConfStaticGlobalAddrTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2, 1, 8),
    _CnatConfStaticGlobalAddrTo_Type()
)
cnatConfStaticGlobalAddrTo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfStaticGlobalAddrTo.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticGlobalAddrTo.setDescription("This object specifies the last IP address of the range of IP addresses being mapped to. If only a single address is being mapped to, the value of this object is equal to the value of cnatConfStaticGlobalAddrFrom.The number addresses in the range defined by cnatConfStaticGlobalAddrFrom and cnatConfStaticGlobalAddrTo should be equal to the number of addresses in the range defined by cnatConfStaticLocalAddrFrom and cnatConfStaticLocalAddrTo. ")


class _CnatConfStaticGlobalPortFrom_Type(Integer32):
    """Custom type cnatConfStaticGlobalPortFrom based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CnatConfStaticGlobalPortFrom_Type.__name__ = "Integer32"
_CnatConfStaticGlobalPortFrom_Object = MibTableColumn
cnatConfStaticGlobalPortFrom = _CnatConfStaticGlobalPortFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2, 1, 9),
    _CnatConfStaticGlobalPortFrom_Type()
)
cnatConfStaticGlobalPortFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfStaticGlobalPortFrom.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticGlobalPortFrom.setDescription("If this conceptual row describes a basic NAT, then the value of this object is '0'. If this conceptual row describes NAPT, then the value of this object specifies the first port number in the range of ports being mapped to. If the translation specifies a single port, then the value of this object is equal to the value cnatConfStaticGlobalPortTo.")


class _CnatConfStaticGlobalPortTo_Type(Integer32):
    """Custom type cnatConfStaticGlobalPortTo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CnatConfStaticGlobalPortTo_Type.__name__ = "Integer32"
_CnatConfStaticGlobalPortTo_Object = MibTableColumn
cnatConfStaticGlobalPortTo = _CnatConfStaticGlobalPortTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2, 1, 10),
    _CnatConfStaticGlobalPortTo_Type()
)
cnatConfStaticGlobalPortTo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfStaticGlobalPortTo.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticGlobalPortTo.setDescription("If this conceptual row describes a basic NAT, then the value of this object is '0'. If this conceptual describes NAPT, then the value of this object specifies the last port number in the range of ports being to. If the translation specifies a single port, then the value of this object is equal to the value of cnatConfStaticGlobalPortFrom.")


class _CnatConfStaticProtocol_Type(Bits):
    """Custom type cnatConfStaticProtocol based on Bits"""
    namedValues = NamedValues(
        *(("all", 0),
          ("other", 1),
          ("icmp", 2),
          ("udp", 3),
          ("tcp", 4))
    )

_CnatConfStaticProtocol_Type.__name__ = "Bits"
_CnatConfStaticProtocol_Object = MibTableColumn
cnatConfStaticProtocol = _CnatConfStaticProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2, 1, 11),
    _CnatConfStaticProtocol_Type()
)
cnatConfStaticProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfStaticProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticProtocol.setDescription("This object specifies a protocol identifier. If the value of this object is '0', then this basic NAT entry applies to all IP traffic. If the value of this object is non-zero, then this NAT entry only applies to IP traffic with the specified protocol.")


class _CnatConfStaticAddrMapStorageType_Type(StorageType):
    """Custom type cnatConfStaticAddrMapStorageType based on StorageType"""
    defaultValue = 3


_CnatConfStaticAddrMapStorageType_Type.__name__ = "StorageType"
_CnatConfStaticAddrMapStorageType_Object = MibTableColumn
cnatConfStaticAddrMapStorageType = _CnatConfStaticAddrMapStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2, 1, 12),
    _CnatConfStaticAddrMapStorageType_Type()
)
cnatConfStaticAddrMapStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfStaticAddrMapStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticAddrMapStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    cnatConfStaticAddrMapStorageType.setDescription("The storage type for this conceptual row.")
_CnatConfStaticAddrMapStatus_Type = RowStatus
_CnatConfStaticAddrMapStatus_Object = MibTableColumn
cnatConfStaticAddrMapStatus = _CnatConfStaticAddrMapStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 2, 1, 13),
    _CnatConfStaticAddrMapStatus_Type()
)
cnatConfStaticAddrMapStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfStaticAddrMapStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfStaticAddrMapStatus.setDescription("The status of this conceptual row. To create a row in this table, a manager must set this object to either createAndGo(4) or createAndWait(5).")
_CnatConfDynAddrMapTable_Object = MibTable
cnatConfDynAddrMapTable = _CnatConfDynAddrMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cnatConfDynAddrMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynAddrMapTable.setDescription("This table lists dynamic NAT entries. This table has an expansion dependent relationship on the cnatConfTable. When an SNMP entity deletes a conceptual row from the cnatConfTable, then the corresponding entries are deleted from cnatConfDynAddrMapTable.")
_CnatConfDynAddrMapEntry_Object = MibTableRow
cnatConfDynAddrMapEntry = _CnatConfDynAddrMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3, 1)
)
cnatConfDynAddrMapEntry.setIndexNames(
    (0, "CISCO-IETF-NAT-MIB", "cnatConfName"),
    (0, "CISCO-IETF-NAT-MIB", "cnatConfDynAddrMapName"),
)
if mibBuilder.loadTexts:
    cnatConfDynAddrMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynAddrMapEntry.setDescription("A description of a dynamic NAT entry. This entry contributes to the dynamic NAT table of the device.")


class _CnatConfDynAddrMapName_Type(SnmpAdminString):
    """Custom type cnatConfDynAddrMapName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CnatConfDynAddrMapName_Type.__name__ = "SnmpAdminString"
_CnatConfDynAddrMapName_Object = MibTableColumn
cnatConfDynAddrMapName = _CnatConfDynAddrMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3, 1, 1),
    _CnatConfDynAddrMapName_Type()
)
cnatConfDynAddrMapName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnatConfDynAddrMapName.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynAddrMapName.setDescription("An arbitrary, but unique identifier associated with this cnatConfDynAddrMapEntry. The value of this object is unique across both the static address map and the dynamic address map tables.")


class _CnatConfDynAddressMapType_Type(Integer32):
    """Custom type cnatConfDynAddressMapType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("inbound", 1),
          ("outbound", 2),
          ("both", 3))
    )


_CnatConfDynAddressMapType_Type.__name__ = "Integer32"
_CnatConfDynAddressMapType_Object = MibTableColumn
cnatConfDynAddressMapType = _CnatConfDynAddressMapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3, 1, 2),
    _CnatConfDynAddressMapType_Type()
)
cnatConfDynAddressMapType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfDynAddressMapType.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynAddressMapType.setDescription("Address (and Transport-ID) maps may be defined for both inbound and outbound direction. Outbound address map refers to mapping a selected set of addresses from private realm to a selected set of addresses in external realm; whereas inbound address map refers to mapping a set of addresses from the external realm to private realm.")
_CnatConfDynLocalAddrFrom_Type = IpAddress
_CnatConfDynLocalAddrFrom_Object = MibTableColumn
cnatConfDynLocalAddrFrom = _CnatConfDynLocalAddrFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3, 1, 3),
    _CnatConfDynLocalAddrFrom_Type()
)
cnatConfDynLocalAddrFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfDynLocalAddrFrom.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynLocalAddrFrom.setDescription("This object specifies the first IP address of the range of IP addresses mapped by this translation entry.")
_CnatConfDynLocalAddrTo_Type = IpAddress
_CnatConfDynLocalAddrTo_Object = MibTableColumn
cnatConfDynLocalAddrTo = _CnatConfDynLocalAddrTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3, 1, 4),
    _CnatConfDynLocalAddrTo_Type()
)
cnatConfDynLocalAddrTo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfDynLocalAddrTo.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynLocalAddrTo.setDescription("This object specifies the last IP address of the range of IP addresses mapped by this translation entry.")


class _CnatConfDynLocalPortFrom_Type(Integer32):
    """Custom type cnatConfDynLocalPortFrom based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CnatConfDynLocalPortFrom_Type.__name__ = "Integer32"
_CnatConfDynLocalPortFrom_Object = MibTableColumn
cnatConfDynLocalPortFrom = _CnatConfDynLocalPortFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3, 1, 5),
    _CnatConfDynLocalPortFrom_Type()
)
cnatConfDynLocalPortFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfDynLocalPortFrom.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynLocalPortFrom.setDescription("If this conceptual row describes a basic NAT, then the value of this object is '0'. If this conceptual row describes NAPT, then the value of this object specifies the first port number in the range of ports being mapped. If the translation specifies a single port, then the value of this object is equal to the value of cnatConfDynLocalPortTo.")


class _CnatConfDynLocalPortTo_Type(Integer32):
    """Custom type cnatConfDynLocalPortTo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CnatConfDynLocalPortTo_Type.__name__ = "Integer32"
_CnatConfDynLocalPortTo_Object = MibTableColumn
cnatConfDynLocalPortTo = _CnatConfDynLocalPortTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3, 1, 6),
    _CnatConfDynLocalPortTo_Type()
)
cnatConfDynLocalPortTo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatConfDynLocalPortTo.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynLocalPortTo.setDescription("If this conceptual row describes a basic NAT, then the value of this object is '0'. If this conceptual row describes NAPT, then the value of this object specifies the last port number in the range of ports being mapped. If the translation specifies a single port, then the value of this object is equal to the value of cnatConfDynLocalPortFrom.")
_CnatConfDynGlobalAddrFrom_Type = IpAddress
_CnatConfDynGlobalAddrFrom_Object = MibTableColumn
cnatConfDynGlobalAddrFrom = _CnatConfDynGlobalAddrFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3, 1, 7),
    _CnatConfDynGlobalAddrFrom_Type()
)
cnatConfDynGlobalAddrFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfDynGlobalAddrFrom.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynGlobalAddrFrom.setDescription("This object specifies the first IP address of the range of IP addresses being mapped to.")
_CnatConfDynGlobalAddrTo_Type = IpAddress
_CnatConfDynGlobalAddrTo_Object = MibTableColumn
cnatConfDynGlobalAddrTo = _CnatConfDynGlobalAddrTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3, 1, 8),
    _CnatConfDynGlobalAddrTo_Type()
)
cnatConfDynGlobalAddrTo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfDynGlobalAddrTo.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynGlobalAddrTo.setDescription("This object specifies the last IP address of the range of IP addresses being mapped to.")


class _CnatConfDynGlobalPortFrom_Type(Integer32):
    """Custom type cnatConfDynGlobalPortFrom based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CnatConfDynGlobalPortFrom_Type.__name__ = "Integer32"
_CnatConfDynGlobalPortFrom_Object = MibTableColumn
cnatConfDynGlobalPortFrom = _CnatConfDynGlobalPortFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3, 1, 9),
    _CnatConfDynGlobalPortFrom_Type()
)
cnatConfDynGlobalPortFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfDynGlobalPortFrom.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynGlobalPortFrom.setDescription("If this conceptual row describes a basic NAT, then the value of this object is '0'. If this conceptual row describes NAPT, then the value of this object specifies the first port number in the range of ports being mapped to. If the translation specifies a single port, then the value of this object is equal to the value of cnatConfDynGlobalPortTo.")


class _CnatConfDynGlobalPortTo_Type(Integer32):
    """Custom type cnatConfDynGlobalPortTo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CnatConfDynGlobalPortTo_Type.__name__ = "Integer32"
_CnatConfDynGlobalPortTo_Object = MibTableColumn
cnatConfDynGlobalPortTo = _CnatConfDynGlobalPortTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3, 1, 10),
    _CnatConfDynGlobalPortTo_Type()
)
cnatConfDynGlobalPortTo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfDynGlobalPortTo.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynGlobalPortTo.setDescription("If this conceptual row describes a basic NAT, then the value of this object is '0'. If this conceptual row describes NAPT, then the value of this object specifies the last port number in the range of ports being mapped to. If the translation specifies a single port, then the value of this object is equal to the value of cnatConfDynGlobalPortFrom.")


class _CnatConfDynProtocol_Type(Bits):
    """Custom type cnatConfDynProtocol based on Bits"""
    namedValues = NamedValues(
        *(("all", 0),
          ("other", 1),
          ("icmp", 2),
          ("udp", 3),
          ("tcp", 4))
    )

_CnatConfDynProtocol_Type.__name__ = "Bits"
_CnatConfDynProtocol_Object = MibTableColumn
cnatConfDynProtocol = _CnatConfDynProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3, 1, 11),
    _CnatConfDynProtocol_Type()
)
cnatConfDynProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfDynProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynProtocol.setDescription("This object specifies a protocol identifier. If the value of this object is '0', then this basic NAT entry applies to all IP traffic. If the value of this object is non-zero, then this NAT entry only applies to IP traffic with the specified protocol.")


class _CnatConfDynAddrMapStorageType_Type(StorageType):
    """Custom type cnatConfDynAddrMapStorageType based on StorageType"""
    defaultValue = 3


_CnatConfDynAddrMapStorageType_Type.__name__ = "StorageType"
_CnatConfDynAddrMapStorageType_Object = MibTableColumn
cnatConfDynAddrMapStorageType = _CnatConfDynAddrMapStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3, 1, 12),
    _CnatConfDynAddrMapStorageType_Type()
)
cnatConfDynAddrMapStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfDynAddrMapStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynAddrMapStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    cnatConfDynAddrMapStorageType.setDescription("The storage type for this conceptual row.")
_CnatConfDynAddrMapStatus_Type = RowStatus
_CnatConfDynAddrMapStatus_Object = MibTableColumn
cnatConfDynAddrMapStatus = _CnatConfDynAddrMapStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 3, 1, 13),
    _CnatConfDynAddrMapStatus_Type()
)
cnatConfDynAddrMapStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatConfDynAddrMapStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfDynAddrMapStatus.setDescription("The status of this conceptual row. To create a row in this table, a manager must set this object to either createAndGo(4) or createAndWait(5).")
_CnatInterfaceTable_Object = MibTable
cnatInterfaceTable = _CnatInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cnatInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    cnatInterfaceTable.setDescription("This table holds information regarding the interface on which NAT is enabled.")
_CnatInterfaceEntry_Object = MibTableRow
cnatInterfaceEntry = _CnatInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 4, 1)
)
cnatInterfaceEntry.setIndexNames(
    (0, "CISCO-IETF-NAT-MIB", "cnatInterfaceIndex"),
)
if mibBuilder.loadTexts:
    cnatInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnatInterfaceEntry.setDescription("Each entry in the NAT Interface Table holds information regarding an interface on which NAT is enabled.")
_CnatInterfaceIndex_Type = InterfaceIndex
_CnatInterfaceIndex_Object = MibTableColumn
cnatInterfaceIndex = _CnatInterfaceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 4, 1, 1),
    _CnatInterfaceIndex_Type()
)
cnatInterfaceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnatInterfaceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnatInterfaceIndex.setDescription("The ifIndex of the interface on which NAT is enabled.")


class _CnatInterfaceRealm_Type(Integer32):
    """Custom type cnatInterfaceRealm based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("private", 1),
          ("public", 2))
    )


_CnatInterfaceRealm_Type.__name__ = "Integer32"
_CnatInterfaceRealm_Object = MibTableColumn
cnatInterfaceRealm = _CnatInterfaceRealm_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 4, 1, 2),
    _CnatInterfaceRealm_Type()
)
cnatInterfaceRealm.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatInterfaceRealm.setStatus("current")
if mibBuilder.loadTexts:
    cnatInterfaceRealm.setDescription("This object identifies whether this interface is connected to the private or the public realm.")


class _CnatInterfaceStorageType_Type(StorageType):
    """Custom type cnatInterfaceStorageType based on StorageType"""
    defaultValue = 3


_CnatInterfaceStorageType_Type.__name__ = "StorageType"
_CnatInterfaceStorageType_Object = MibTableColumn
cnatInterfaceStorageType = _CnatInterfaceStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 4, 1, 3),
    _CnatInterfaceStorageType_Type()
)
cnatInterfaceStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatInterfaceStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cnatInterfaceStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    cnatInterfaceStorageType.setDescription("The storage type for this conceptual row.")
_CnatInterfaceStatus_Type = RowStatus
_CnatInterfaceStatus_Object = MibTableColumn
cnatInterfaceStatus = _CnatInterfaceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 1, 4, 1, 4),
    _CnatInterfaceStatus_Type()
)
cnatInterfaceStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnatInterfaceStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnatInterfaceStatus.setDescription("Status of NAT on this interface. An active status indicates that NAT is enabled on this interface.")
_CnatBind_ObjectIdentity = ObjectIdentity
cnatBind = _CnatBind_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2)
)
_CnatAddrBindNumberOfEntries_Type = Gauge32
_CnatAddrBindNumberOfEntries_Object = MibScalar
cnatAddrBindNumberOfEntries = _CnatAddrBindNumberOfEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 1),
    _CnatAddrBindNumberOfEntries_Type()
)
cnatAddrBindNumberOfEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrBindNumberOfEntries.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrBindNumberOfEntries.setDescription("This object maintains a count of the number of entries that currently exist in the cnatAddrBindTable.")
_CnatAddrBindTable_Object = MibTable
cnatAddrBindTable = _CnatAddrBindTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cnatAddrBindTable.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrBindTable.setDescription("This table holds information about the currently active NAT BINDs.")
_CnatAddrBindEntry_Object = MibTableRow
cnatAddrBindEntry = _CnatAddrBindEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 2, 1)
)
cnatAddrBindEntry.setIndexNames(
    (0, "CISCO-IETF-NAT-MIB", "cnatAddrBindLocalAddr"),
)
if mibBuilder.loadTexts:
    cnatAddrBindEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrBindEntry.setDescription("Each entry in the NAT BIND table holds information about a NAT BIND that is currently active.")
_CnatAddrBindLocalAddr_Type = IpAddress
_CnatAddrBindLocalAddr_Object = MibTableColumn
cnatAddrBindLocalAddr = _CnatAddrBindLocalAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 2, 1, 1),
    _CnatAddrBindLocalAddr_Type()
)
cnatAddrBindLocalAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnatAddrBindLocalAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrBindLocalAddr.setDescription("This object represents the private-realm specific network layer address, which maps to the public-realm address represented by cnatAddrBindGlobalAddr.")
_CnatAddrBindGlobalAddr_Type = IpAddress
_CnatAddrBindGlobalAddr_Object = MibTableColumn
cnatAddrBindGlobalAddr = _CnatAddrBindGlobalAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 2, 1, 2),
    _CnatAddrBindGlobalAddr_Type()
)
cnatAddrBindGlobalAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrBindGlobalAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrBindGlobalAddr.setDescription("This object represents the public-realm network layer address that maps to the private-realm network layer address represented by cnatAddrBindLocalAddr.")
_CnatAddrBindId_Type = Unsigned32
_CnatAddrBindId_Object = MibTableColumn
cnatAddrBindId = _CnatAddrBindId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 2, 1, 3),
    _CnatAddrBindId_Type()
)
cnatAddrBindId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrBindId.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrBindId.setDescription("This object represents a BIND id that is dynamically assigned to each BIND by a NAT enabled device. Each BIND is represented by a unique BIND id across both, the Address bind and Address-Port bind tables.")


class _CnatAddrBindDirection_Type(Integer32):
    """Custom type cnatAddrBindDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("uniDirectional", 1),
          ("biDirectional", 2))
    )


_CnatAddrBindDirection_Type.__name__ = "Integer32"
_CnatAddrBindDirection_Object = MibTableColumn
cnatAddrBindDirection = _CnatAddrBindDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 2, 1, 4),
    _CnatAddrBindDirection_Type()
)
cnatAddrBindDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrBindDirection.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrBindDirection.setDescription("This object represents the direction of the BIND. A BIND may be either uni-directional or bi-directional, same as the orientation of the address map, based on which this bind is formed. The direction of this bind is with reference to the private realm.")


class _CnatAddrBindType_Type(Integer32):
    """Custom type cnatAddrBindType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("static", 1),
          ("dynamic", 2))
    )


_CnatAddrBindType_Type.__name__ = "Integer32"
_CnatAddrBindType_Object = MibTableColumn
cnatAddrBindType = _CnatAddrBindType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 2, 1, 5),
    _CnatAddrBindType_Type()
)
cnatAddrBindType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrBindType.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrBindType.setDescription("This object indicates whether the BIND is static or dynamic.")


class _CnatAddrBindConfName_Type(SnmpAdminString):
    """Custom type cnatAddrBindConfName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CnatAddrBindConfName_Type.__name__ = "SnmpAdminString"
_CnatAddrBindConfName_Object = MibTableColumn
cnatAddrBindConfName = _CnatAddrBindConfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 2, 1, 6),
    _CnatAddrBindConfName_Type()
)
cnatAddrBindConfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrBindConfName.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrBindConfName.setDescription("This object is a pointer to the cnatConfTable entry (and the parameters of that entry) which was used in creating this BIND.")
_CnatAddrBindSessionCount_Type = Gauge32
_CnatAddrBindSessionCount_Object = MibTableColumn
cnatAddrBindSessionCount = _CnatAddrBindSessionCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 2, 1, 7),
    _CnatAddrBindSessionCount_Type()
)
cnatAddrBindSessionCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrBindSessionCount.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrBindSessionCount.setDescription("Number of sessions currently using this BIND.")
_CnatAddrBindCurrentIdleTime_Type = TimeTicks
_CnatAddrBindCurrentIdleTime_Object = MibTableColumn
cnatAddrBindCurrentIdleTime = _CnatAddrBindCurrentIdleTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 2, 1, 8),
    _CnatAddrBindCurrentIdleTime_Type()
)
cnatAddrBindCurrentIdleTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrBindCurrentIdleTime.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrBindCurrentIdleTime.setDescription("At any given instance of time, this object indicates the time that this BIND has been idle with no sessions attached to it. The value represented by this object is of relevance only when the value of Maximum Idle time (cnatConfMaxBindIdleTime) is non-zero.")
_CnatAddrBindInTranslate_Type = Counter32
_CnatAddrBindInTranslate_Object = MibTableColumn
cnatAddrBindInTranslate = _CnatAddrBindInTranslate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 2, 1, 9),
    _CnatAddrBindInTranslate_Type()
)
cnatAddrBindInTranslate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrBindInTranslate.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrBindInTranslate.setDescription("The number of inbound packets that were translated as per this BIND entry.")
_CnatAddrBindOutTranslate_Type = Counter32
_CnatAddrBindOutTranslate_Object = MibTableColumn
cnatAddrBindOutTranslate = _CnatAddrBindOutTranslate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 2, 1, 10),
    _CnatAddrBindOutTranslate_Type()
)
cnatAddrBindOutTranslate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrBindOutTranslate.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrBindOutTranslate.setDescription("The number of outbound packets that were translated as per this BIND entry.")
_CnatAddrPortBindNumberOfEntries_Type = Gauge32
_CnatAddrPortBindNumberOfEntries_Object = MibScalar
cnatAddrPortBindNumberOfEntries = _CnatAddrPortBindNumberOfEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 3),
    _CnatAddrPortBindNumberOfEntries_Type()
)
cnatAddrPortBindNumberOfEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrPortBindNumberOfEntries.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindNumberOfEntries.setDescription("This object maintains a count of the number of entries that currently exist in the cnatAddrPortBindTable.")
_CnatAddrPortBindTable_Object = MibTable
cnatAddrPortBindTable = _CnatAddrPortBindTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cnatAddrPortBindTable.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindTable.setDescription("This table holds information about the currently active NAPT BINDs.")
_CnatAddrPortBindEntry_Object = MibTableRow
cnatAddrPortBindEntry = _CnatAddrPortBindEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4, 1)
)
cnatAddrPortBindEntry.setIndexNames(
    (0, "CISCO-IETF-NAT-MIB", "cnatAddrPortBindLocalAddr"),
    (0, "CISCO-IETF-NAT-MIB", "cnatAddrPortBindLocalPort"),
    (0, "CISCO-IETF-NAT-MIB", "cnatAddrPortBindProtocol"),
)
if mibBuilder.loadTexts:
    cnatAddrPortBindEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindEntry.setDescription("Each entry in the this table holds information a NAPT BIND that is currently active.")
_CnatAddrPortBindLocalAddr_Type = IpAddress
_CnatAddrPortBindLocalAddr_Object = MibTableColumn
cnatAddrPortBindLocalAddr = _CnatAddrPortBindLocalAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4, 1, 1),
    _CnatAddrPortBindLocalAddr_Type()
)
cnatAddrPortBindLocalAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnatAddrPortBindLocalAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindLocalAddr.setDescription("This object represents the private-realm specific network layer address which, in conjunction with cnatAddrPortBindLocalPort, maps to the public-realm network layer address and transport id represented by cnatAddrPortBindGlobalAddr and cnatAddrPortBindGlobalPort respectively.")


class _CnatAddrPortBindLocalPort_Type(Integer32):
    """Custom type cnatAddrPortBindLocalPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CnatAddrPortBindLocalPort_Type.__name__ = "Integer32"
_CnatAddrPortBindLocalPort_Object = MibTableColumn
cnatAddrPortBindLocalPort = _CnatAddrPortBindLocalPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4, 1, 2),
    _CnatAddrPortBindLocalPort_Type()
)
cnatAddrPortBindLocalPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnatAddrPortBindLocalPort.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindLocalPort.setDescription("This object represents the private-realm specific port number (or query ID in case of ICMP messages) which, in conjunction with cnatAddrPortBindLocalAddr, maps to the public-realm network layer address and transport id represented by cnatAddrPortBindGlobalAddr and cnatAddrPortBindGlobalPort respectively.")


class _CnatAddrPortBindProtocol_Type(Bits):
    """Custom type cnatAddrPortBindProtocol based on Bits"""
    namedValues = NamedValues(
        *(("all", 0),
          ("other", 1),
          ("icmp", 2),
          ("udp", 3),
          ("tcp", 4))
    )

_CnatAddrPortBindProtocol_Type.__name__ = "Bits"
_CnatAddrPortBindProtocol_Object = MibTableColumn
cnatAddrPortBindProtocol = _CnatAddrPortBindProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4, 1, 3),
    _CnatAddrPortBindProtocol_Type()
)
cnatAddrPortBindProtocol.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnatAddrPortBindProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindProtocol.setDescription("This object specifies a protocol identifier. If the value of this object is '0', then this BIND entry applies to all IP traffic. If the value of this object is non-zero, then this NAT entry only applies to IP traffic with the specified protocol.")
_CnatAddrPortBindGlobalAddr_Type = IpAddress
_CnatAddrPortBindGlobalAddr_Object = MibTableColumn
cnatAddrPortBindGlobalAddr = _CnatAddrPortBindGlobalAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4, 1, 4),
    _CnatAddrPortBindGlobalAddr_Type()
)
cnatAddrPortBindGlobalAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrPortBindGlobalAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindGlobalAddr.setDescription("This object represents the public-realm specific network layer address that, in conjunction with cnatAddrPortBindGlobalPort, maps to the private-realm network layer address and transport id represented by cnatAddrPortBindLocalAddr and cnatAddrPortBindLocalPort respectively.")


class _CnatAddrPortBindGlobalPort_Type(Integer32):
    """Custom type cnatAddrPortBindGlobalPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CnatAddrPortBindGlobalPort_Type.__name__ = "Integer32"
_CnatAddrPortBindGlobalPort_Object = MibTableColumn
cnatAddrPortBindGlobalPort = _CnatAddrPortBindGlobalPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4, 1, 5),
    _CnatAddrPortBindGlobalPort_Type()
)
cnatAddrPortBindGlobalPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrPortBindGlobalPort.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindGlobalPort.setDescription("This object represents the port number (or query id in case of ICMP) that, in conjunction with cnatAddrPortBindGlobalAddr, maps to the private-realm network layer address and transport id represented by cnatAddrPortBindLocalAddr and cnatAddrPortBindLocalPort respectively.")
_CnatAddrPortBindId_Type = Unsigned32
_CnatAddrPortBindId_Object = MibTableColumn
cnatAddrPortBindId = _CnatAddrPortBindId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4, 1, 6),
    _CnatAddrPortBindId_Type()
)
cnatAddrPortBindId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrPortBindId.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindId.setDescription("This object represents a BIND id that is dynamically assigned to each BIND by a NAT enabled device. Each BIND is represented by a unique BIND id across both, the Address Bind and Address-Port Bind tables.")


class _CnatAddrPortBindDirection_Type(Integer32):
    """Custom type cnatAddrPortBindDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("uniDirectional", 1),
          ("biDirectional", 2))
    )


_CnatAddrPortBindDirection_Type.__name__ = "Integer32"
_CnatAddrPortBindDirection_Object = MibTableColumn
cnatAddrPortBindDirection = _CnatAddrPortBindDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4, 1, 7),
    _CnatAddrPortBindDirection_Type()
)
cnatAddrPortBindDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrPortBindDirection.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindDirection.setDescription("This object represents the direction of the BIND. A BIND may be either uni-directional or bi-directional, same as the orientation of the address map, based on which this bind is formed. The direction of this bind is with reference to the private realm.")


class _CnatAddrPortBindType_Type(Integer32):
    """Custom type cnatAddrPortBindType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("static", 1),
          ("dynamic", 2))
    )


_CnatAddrPortBindType_Type.__name__ = "Integer32"
_CnatAddrPortBindType_Object = MibTableColumn
cnatAddrPortBindType = _CnatAddrPortBindType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4, 1, 8),
    _CnatAddrPortBindType_Type()
)
cnatAddrPortBindType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrPortBindType.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindType.setDescription("This object indicates whether the BIND is static or dynamic.")
_CnatAddrPortBindConfName_Type = SnmpAdminString
_CnatAddrPortBindConfName_Object = MibTableColumn
cnatAddrPortBindConfName = _CnatAddrPortBindConfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4, 1, 9),
    _CnatAddrPortBindConfName_Type()
)
cnatAddrPortBindConfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrPortBindConfName.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindConfName.setDescription("This object is a pointer to the cnatConfTable entry (and the parameters of that entry) which was used in creating this BIND.")
_CnatAddrPortBindSessionCount_Type = Gauge32
_CnatAddrPortBindSessionCount_Object = MibTableColumn
cnatAddrPortBindSessionCount = _CnatAddrPortBindSessionCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4, 1, 10),
    _CnatAddrPortBindSessionCount_Type()
)
cnatAddrPortBindSessionCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrPortBindSessionCount.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindSessionCount.setDescription("Number of sessions currently using this BIND.")
_CnatAddrPortBindCurrentIdleTime_Type = TimeTicks
_CnatAddrPortBindCurrentIdleTime_Object = MibTableColumn
cnatAddrPortBindCurrentIdleTime = _CnatAddrPortBindCurrentIdleTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4, 1, 11),
    _CnatAddrPortBindCurrentIdleTime_Type()
)
cnatAddrPortBindCurrentIdleTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrPortBindCurrentIdleTime.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindCurrentIdleTime.setDescription("At any given instance of time, this object indicates the time that this BIND has been idle with no sessions attached to it. The value represented by this object is of relevance only when the value of Maximum Idle time (cnatConfMaxBindIdleTime) is non-zero.")
_CnatAddrPortBindInTranslate_Type = Counter32
_CnatAddrPortBindInTranslate_Object = MibTableColumn
cnatAddrPortBindInTranslate = _CnatAddrPortBindInTranslate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4, 1, 12),
    _CnatAddrPortBindInTranslate_Type()
)
cnatAddrPortBindInTranslate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrPortBindInTranslate.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindInTranslate.setDescription("The number of inbound packets that were translated as per this BIND entry.")
_CnatAddrPortBindOutTranslate_Type = Counter32
_CnatAddrPortBindOutTranslate_Object = MibTableColumn
cnatAddrPortBindOutTranslate = _CnatAddrPortBindOutTranslate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 4, 1, 13),
    _CnatAddrPortBindOutTranslate_Type()
)
cnatAddrPortBindOutTranslate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrPortBindOutTranslate.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrPortBindOutTranslate.setDescription("The number of outbound packets that were translated as per this BIND entry.")
_CnatSessionTable_Object = MibTable
cnatSessionTable = _CnatSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cnatSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionTable.setDescription("The (conceptual) table containing one entry for each NAT session currently active on this NAT device.")
_CnatSessionEntry_Object = MibTableRow
cnatSessionEntry = _CnatSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1)
)
cnatSessionEntry.setIndexNames(
    (0, "CISCO-IETF-NAT-MIB", "cnatSessionBindId"),
    (0, "CISCO-IETF-NAT-MIB", "cnatSessionId"),
)
if mibBuilder.loadTexts:
    cnatSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionEntry.setDescription("An entry (conceptual row) containing information about an active NAT session on this NAT device.")
_CnatSessionBindId_Type = Unsigned32
_CnatSessionBindId_Object = MibTableColumn
cnatSessionBindId = _CnatSessionBindId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 1),
    _CnatSessionBindId_Type()
)
cnatSessionBindId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnatSessionBindId.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionBindId.setDescription("This object represents a BIND id that is dynamically assigned to each BIND by a NAT enabled device. This bind id is that same as represented by the BindId objects in the Address bind and Address-Port bind tables.")
_CnatSessionId_Type = Unsigned32
_CnatSessionId_Object = MibTableColumn
cnatSessionId = _CnatSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 2),
    _CnatSessionId_Type()
)
cnatSessionId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnatSessionId.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionId.setDescription("The session ID for this NAT session.")


class _CnatSessionDirection_Type(Integer32):
    """Custom type cnatSessionDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("inbound", 1),
          ("outbound", 2))
    )


_CnatSessionDirection_Type.__name__ = "Integer32"
_CnatSessionDirection_Object = MibTableColumn
cnatSessionDirection = _CnatSessionDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 3),
    _CnatSessionDirection_Type()
)
cnatSessionDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionDirection.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionDirection.setDescription("The direction of this session with respect to the local network. 'inbound' indicates that this session was initiated from the public network into the private network. 'outbound' indicates that this session was initiated from the private network into the public network.")
_CnatSessionUpTime_Type = TimeTicks
_CnatSessionUpTime_Object = MibTableColumn
cnatSessionUpTime = _CnatSessionUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 4),
    _CnatSessionUpTime_Type()
)
cnatSessionUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionUpTime.setDescription("The up time of this session in one-hundredths of a second.")
_CnatSessionProtocolType_Type = NATProtocolType
_CnatSessionProtocolType_Object = MibTableColumn
cnatSessionProtocolType = _CnatSessionProtocolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 5),
    _CnatSessionProtocolType_Type()
)
cnatSessionProtocolType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionProtocolType.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionProtocolType.setDescription("The protocol type of this session. TCP and UDP sessions are uniquely identified by the tuple of (source IP address, source UDP/TCP port, destination IP address, destination TCP/UCP port). ICMP query sessions are identified by the tuple of (source IP address, ICMP query ID, destination IP address).")
_CnatSessionOrigPrivateAddr_Type = IpAddress
_CnatSessionOrigPrivateAddr_Object = MibTableColumn
cnatSessionOrigPrivateAddr = _CnatSessionOrigPrivateAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 6),
    _CnatSessionOrigPrivateAddr_Type()
)
cnatSessionOrigPrivateAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionOrigPrivateAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionOrigPrivateAddr.setDescription("The original IP address of the session endpoint that lies in the private network.")
_CnatSessionTransPrivateAddr_Type = IpAddress
_CnatSessionTransPrivateAddr_Object = MibTableColumn
cnatSessionTransPrivateAddr = _CnatSessionTransPrivateAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 7),
    _CnatSessionTransPrivateAddr_Type()
)
cnatSessionTransPrivateAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionTransPrivateAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionTransPrivateAddr.setDescription("The translated IP address of the session endpoint that lies in the private network. The value of this object is equal to that of the original public IP Address (cnatSessionOrigPrivateAddr) when there is no translation.")


class _CnatSessionOrigPrivatePort_Type(Integer32):
    """Custom type cnatSessionOrigPrivatePort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CnatSessionOrigPrivatePort_Type.__name__ = "Integer32"
_CnatSessionOrigPrivatePort_Object = MibTableColumn
cnatSessionOrigPrivatePort = _CnatSessionOrigPrivatePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 8),
    _CnatSessionOrigPrivatePort_Type()
)
cnatSessionOrigPrivatePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionOrigPrivatePort.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionOrigPrivatePort.setDescription("The original transport port of the session endpoint that belongs to the private network. If this is an ICMP session then the value is the ICMP request ID.")


class _CnatSessionTransPrivatePort_Type(Integer32):
    """Custom type cnatSessionTransPrivatePort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CnatSessionTransPrivatePort_Type.__name__ = "Integer32"
_CnatSessionTransPrivatePort_Object = MibTableColumn
cnatSessionTransPrivatePort = _CnatSessionTransPrivatePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 9),
    _CnatSessionTransPrivatePort_Type()
)
cnatSessionTransPrivatePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionTransPrivatePort.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionTransPrivatePort.setDescription("The translated transport port of the session that lies in the private network. The value of this object is equal to that of the original transport port (cnatSessionOrigPrivatePort) when there is no translation.")
_CnatSessionOrigPublicAddr_Type = IpAddress
_CnatSessionOrigPublicAddr_Object = MibTableColumn
cnatSessionOrigPublicAddr = _CnatSessionOrigPublicAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 10),
    _CnatSessionOrigPublicAddr_Type()
)
cnatSessionOrigPublicAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionOrigPublicAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionOrigPublicAddr.setDescription("The original IP address of the session endpoint that lies in the public network.")
_CnatSessionTransPublicAddr_Type = IpAddress
_CnatSessionTransPublicAddr_Object = MibTableColumn
cnatSessionTransPublicAddr = _CnatSessionTransPublicAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 11),
    _CnatSessionTransPublicAddr_Type()
)
cnatSessionTransPublicAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionTransPublicAddr.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionTransPublicAddr.setDescription("The translated IP address of the session endpoint that belongs to the public network. The value of this object is equal to that of the original public IP Address (cnatSessionOrigPublicAddr) when there is no translation.")


class _CnatSessionOrigPublicPort_Type(Integer32):
    """Custom type cnatSessionOrigPublicPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CnatSessionOrigPublicPort_Type.__name__ = "Integer32"
_CnatSessionOrigPublicPort_Object = MibTableColumn
cnatSessionOrigPublicPort = _CnatSessionOrigPublicPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 12),
    _CnatSessionOrigPublicPort_Type()
)
cnatSessionOrigPublicPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionOrigPublicPort.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionOrigPublicPort.setDescription("The original transport port of the session endpoint that belongs to the public network. If this is an ICMP session then the value contains the ICMP request ID.")


class _CnatSessionTransPublicPort_Type(Integer32):
    """Custom type cnatSessionTransPublicPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CnatSessionTransPublicPort_Type.__name__ = "Integer32"
_CnatSessionTransPublicPort_Object = MibTableColumn
cnatSessionTransPublicPort = _CnatSessionTransPublicPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 13),
    _CnatSessionTransPublicPort_Type()
)
cnatSessionTransPublicPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionTransPublicPort.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionTransPublicPort.setDescription("The translated transport port of the session endpoint that belongs to the public network. The value of this object is equal to that of the original transport port (cnatSessionOrigPublicPort) when there is no translation.")
_CnatSessionCurrentIdletime_Type = TimeTicks
_CnatSessionCurrentIdletime_Object = MibTableColumn
cnatSessionCurrentIdletime = _CnatSessionCurrentIdletime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 14),
    _CnatSessionCurrentIdletime_Type()
)
cnatSessionCurrentIdletime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionCurrentIdletime.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionCurrentIdletime.setDescription("The time in one-hundredths of a second since a packet belonging to this session was last detected.")
_CnatSessionSecondBindId_Type = Unsigned32
_CnatSessionSecondBindId_Object = MibTableColumn
cnatSessionSecondBindId = _CnatSessionSecondBindId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 15),
    _CnatSessionSecondBindId_Type()
)
cnatSessionSecondBindId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionSecondBindId.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionSecondBindId.setDescription("The natBindId of the 'other' NAT binding incase of Twice NAT. An instance of this object contains a valid value only if the binding type for this session is TwiceNAT.")
_CnatSessionInTranslate_Type = Counter32
_CnatSessionInTranslate_Object = MibTableColumn
cnatSessionInTranslate = _CnatSessionInTranslate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 16),
    _CnatSessionInTranslate_Type()
)
cnatSessionInTranslate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionInTranslate.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionInTranslate.setDescription("The number of inbound packets that were translated by this session.")
_CnatSessionOutTranslate_Type = Counter32
_CnatSessionOutTranslate_Object = MibTableColumn
cnatSessionOutTranslate = _CnatSessionOutTranslate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 2, 5, 1, 17),
    _CnatSessionOutTranslate_Type()
)
cnatSessionOutTranslate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatSessionOutTranslate.setStatus("current")
if mibBuilder.loadTexts:
    cnatSessionOutTranslate.setDescription("The number of outbound packets that were translated by this session.")
_CnatStatistics_ObjectIdentity = ObjectIdentity
cnatStatistics = _CnatStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3)
)
_CnatProtocolStatsTable_Object = MibTable
cnatProtocolStatsTable = _CnatProtocolStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cnatProtocolStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cnatProtocolStatsTable.setDescription("The (conceptual) table containing per protocol NAT statistics.")
_CnatProtocolStatsEntry_Object = MibTableRow
cnatProtocolStatsEntry = _CnatProtocolStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 1, 1)
)
cnatProtocolStatsEntry.setIndexNames(
    (0, "CISCO-IETF-NAT-MIB", "cnatProtocolStatsName"),
)
if mibBuilder.loadTexts:
    cnatProtocolStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnatProtocolStatsEntry.setDescription("An entry (conceptual row) containing NAT statistics pertaining to a particular protocol.")
_CnatProtocolStatsName_Type = NATProtocolType
_CnatProtocolStatsName_Object = MibTableColumn
cnatProtocolStatsName = _CnatProtocolStatsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 1, 1, 1),
    _CnatProtocolStatsName_Type()
)
cnatProtocolStatsName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnatProtocolStatsName.setStatus("current")
if mibBuilder.loadTexts:
    cnatProtocolStatsName.setDescription("This object represents the protocol pertaining to which statistics are reported.")
_CnatProtocolStatsInTranslate_Type = Counter32
_CnatProtocolStatsInTranslate_Object = MibTableColumn
cnatProtocolStatsInTranslate = _CnatProtocolStatsInTranslate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 1, 1, 2),
    _CnatProtocolStatsInTranslate_Type()
)
cnatProtocolStatsInTranslate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatProtocolStatsInTranslate.setStatus("current")
if mibBuilder.loadTexts:
    cnatProtocolStatsInTranslate.setDescription("The number of inbound packets, pertaining to the protocol identified by cnatProtocolStatsName, that underwent NAT.")
_CnatProtocolStatsOutTranslate_Type = Counter32
_CnatProtocolStatsOutTranslate_Object = MibTableColumn
cnatProtocolStatsOutTranslate = _CnatProtocolStatsOutTranslate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 1, 1, 3),
    _CnatProtocolStatsOutTranslate_Type()
)
cnatProtocolStatsOutTranslate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatProtocolStatsOutTranslate.setStatus("current")
if mibBuilder.loadTexts:
    cnatProtocolStatsOutTranslate.setDescription("The number of outbound packets, pertaining to the protocol identified by cnatProtocolStatsName, that underwent NAT.")
_CnatProtocolStatsRejectCount_Type = Counter32
_CnatProtocolStatsRejectCount_Object = MibTableColumn
cnatProtocolStatsRejectCount = _CnatProtocolStatsRejectCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 1, 1, 4),
    _CnatProtocolStatsRejectCount_Type()
)
cnatProtocolStatsRejectCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatProtocolStatsRejectCount.setStatus("current")
if mibBuilder.loadTexts:
    cnatProtocolStatsRejectCount.setDescription("The number of packets, pertaining to the protocol identified by cnatProtocolStatsName, that had to be rejected/dropped due to lack of resources. These rejections could be due to session timeout, resource unavailability etc.")
_CnatAddrMapStatsTable_Object = MibTable
cnatAddrMapStatsTable = _CnatAddrMapStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cnatAddrMapStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrMapStatsTable.setDescription("The (conceptual) table containing per address map NAT statistics.")
_CnatAddrMapStatsEntry_Object = MibTableRow
cnatAddrMapStatsEntry = _CnatAddrMapStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 2, 1)
)
cnatAddrMapStatsEntry.setIndexNames(
    (0, "CISCO-IETF-NAT-MIB", "cnatAddrMapStatsConfName"),
    (0, "CISCO-IETF-NAT-MIB", "cnatAddrMapStatsMapName"),
)
if mibBuilder.loadTexts:
    cnatAddrMapStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrMapStatsEntry.setDescription("An entry (conceptual row) containing NAT statistics per address map.")


class _CnatAddrMapStatsConfName_Type(SnmpAdminString):
    """Custom type cnatAddrMapStatsConfName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CnatAddrMapStatsConfName_Type.__name__ = "SnmpAdminString"
_CnatAddrMapStatsConfName_Object = MibTableColumn
cnatAddrMapStatsConfName = _CnatAddrMapStatsConfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 2, 1, 1),
    _CnatAddrMapStatsConfName_Type()
)
cnatAddrMapStatsConfName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnatAddrMapStatsConfName.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrMapStatsConfName.setDescription("The name of the configuration (from the cnatConfTable), regarding which statistics are being reported. The configuration name along with Map name uniquely identifies an entry across both (static and dynamic) Address Map tables.")


class _CnatAddrMapStatsMapName_Type(SnmpAdminString):
    """Custom type cnatAddrMapStatsMapName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CnatAddrMapStatsMapName_Type.__name__ = "SnmpAdminString"
_CnatAddrMapStatsMapName_Object = MibTableColumn
cnatAddrMapStatsMapName = _CnatAddrMapStatsMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 2, 1, 2),
    _CnatAddrMapStatsMapName_Type()
)
cnatAddrMapStatsMapName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnatAddrMapStatsMapName.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrMapStatsMapName.setDescription("The name of the Address Map (from the cnatConfStaticAddrMapTable/cnatConfDynAddrMapTable), regarding which statistics are being reported. The configuration name along with Map name uniquely identifies an entry across both (static and dynamic) Address Map tables.")
_CnatAddrMapStatsInTranslate_Type = Counter32
_CnatAddrMapStatsInTranslate_Object = MibTableColumn
cnatAddrMapStatsInTranslate = _CnatAddrMapStatsInTranslate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 2, 1, 3),
    _CnatAddrMapStatsInTranslate_Type()
)
cnatAddrMapStatsInTranslate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrMapStatsInTranslate.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrMapStatsInTranslate.setDescription("The number of inbound packets, pertaining to this address map entry, that were translated.")
_CnatAddrMapStatsOutTranslate_Type = Counter32
_CnatAddrMapStatsOutTranslate_Object = MibTableColumn
cnatAddrMapStatsOutTranslate = _CnatAddrMapStatsOutTranslate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 2, 1, 4),
    _CnatAddrMapStatsOutTranslate_Type()
)
cnatAddrMapStatsOutTranslate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrMapStatsOutTranslate.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrMapStatsOutTranslate.setDescription("The number of outbound packets, pertaining to this address map entry, that were translated.")
_CnatAddrMapStatsNoResource_Type = Counter32
_CnatAddrMapStatsNoResource_Object = MibTableColumn
cnatAddrMapStatsNoResource = _CnatAddrMapStatsNoResource_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 2, 1, 5),
    _CnatAddrMapStatsNoResource_Type()
)
cnatAddrMapStatsNoResource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrMapStatsNoResource.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrMapStatsNoResource.setDescription("The number of packets, pertaining to this address map entry, that were dropped due to lack of addresses in the address pool identified by this address map. The value of this object should always be zero in case of static address map.")
_CnatAddrMapStatsAddrUsed_Type = Gauge32
_CnatAddrMapStatsAddrUsed_Object = MibTableColumn
cnatAddrMapStatsAddrUsed = _CnatAddrMapStatsAddrUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 2, 1, 6),
    _CnatAddrMapStatsAddrUsed_Type()
)
cnatAddrMapStatsAddrUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatAddrMapStatsAddrUsed.setStatus("current")
if mibBuilder.loadTexts:
    cnatAddrMapStatsAddrUsed.setDescription("The number of addresses, pertaining to this address map, that are currently being used from the nat pool. The value of this object is irrelevant if the address map in question is a static address map.")
_CnatInterfaceStatsTable_Object = MibTable
cnatInterfaceStatsTable = _CnatInterfaceStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cnatInterfaceStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cnatInterfaceStatsTable.setDescription("This table augments the cnatInterfaceTable and provides statistics information pertaining to the specified interface.")
_CnatInterfaceStatsEntry_Object = MibTableRow
cnatInterfaceStatsEntry = _CnatInterfaceStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 3, 1)
)
if mibBuilder.loadTexts:
    cnatInterfaceStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnatInterfaceStatsEntry.setDescription("Each entry of the cnatInterfaceStatsTable represents stats pertaining to one interface, which is identified by its ifIndex.")
_CnatInterfacePktsIn_Type = Counter32
_CnatInterfacePktsIn_Object = MibTableColumn
cnatInterfacePktsIn = _CnatInterfacePktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 3, 1, 1),
    _CnatInterfacePktsIn_Type()
)
cnatInterfacePktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatInterfacePktsIn.setStatus("current")
if mibBuilder.loadTexts:
    cnatInterfacePktsIn.setDescription("Number of packets received on this interface that were translated.")
_CnatInterfacePktsOut_Type = Counter32
_CnatInterfacePktsOut_Object = MibTableColumn
cnatInterfacePktsOut = _CnatInterfacePktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 1, 3, 3, 1, 2),
    _CnatInterfacePktsOut_Type()
)
cnatInterfacePktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnatInterfacePktsOut.setStatus("current")
if mibBuilder.loadTexts:
    cnatInterfacePktsOut.setDescription("Number of translated packets that were sent out this interface.")
_CiscoNatMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoNatMIBNotificationPrefix = _CiscoNatMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 2)
)
_CiscoNatMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoNatMIBNotifications = _CiscoNatMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 2, 0)
)
_CiscoNatMIBConformance_ObjectIdentity = ObjectIdentity
ciscoNatMIBConformance = _CiscoNatMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 3)
)
_CiscoNatMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoNatMIBCompliances = _CiscoNatMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 3, 1)
)
_CiscoNatMIBGroups_ObjectIdentity = ObjectIdentity
ciscoNatMIBGroups = _CiscoNatMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 3, 2)
)
cnatInterfaceEntry.registerAugmentions(
    ("CISCO-IETF-NAT-MIB",
     "cnatInterfaceStatsEntry")
)
cnatInterfaceStatsEntry.setIndexNames(*cnatInterfaceEntry.getIndexNames())

# Managed Objects groups

cnatConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 3, 2, 1)
)
cnatConfigGroup.setObjects(
      *(("CISCO-IETF-NAT-MIB", "cnatConfServiceType"),
        ("CISCO-IETF-NAT-MIB", "cnatConfTimeoutIcmpIdle"),
        ("CISCO-IETF-NAT-MIB", "cnatConfTimeoutUdpIdle"),
        ("CISCO-IETF-NAT-MIB", "cnatConfTimeoutTcpIdle"),
        ("CISCO-IETF-NAT-MIB", "cnatConfTimeoutTcpNeg"),
        ("CISCO-IETF-NAT-MIB", "cnatConfTimeoutOther"),
        ("CISCO-IETF-NAT-MIB", "cnatConfMaxBindLeaseTime"),
        ("CISCO-IETF-NAT-MIB", "cnatConfMaxBindIdleTime"),
        ("CISCO-IETF-NAT-MIB", "cnatConfStorageType"),
        ("CISCO-IETF-NAT-MIB", "cnatConfStatus"),
        ("CISCO-IETF-NAT-MIB", "cnatConfStaticAddrMapType"),
        ("CISCO-IETF-NAT-MIB", "cnatConfStaticLocalAddrFrom"),
        ("CISCO-IETF-NAT-MIB", "cnatConfStaticLocalAddrTo"),
        ("CISCO-IETF-NAT-MIB", "cnatConfStaticLocalPortFrom"),
        ("CISCO-IETF-NAT-MIB", "cnatConfStaticLocalPortTo"),
        ("CISCO-IETF-NAT-MIB", "cnatConfStaticGlobalAddrFrom"),
        ("CISCO-IETF-NAT-MIB", "cnatConfStaticGlobalAddrTo"),
        ("CISCO-IETF-NAT-MIB", "cnatConfStaticGlobalPortFrom"),
        ("CISCO-IETF-NAT-MIB", "cnatConfStaticGlobalPortTo"),
        ("CISCO-IETF-NAT-MIB", "cnatConfStaticProtocol"),
        ("CISCO-IETF-NAT-MIB", "cnatConfStaticAddrMapStorageType"),
        ("CISCO-IETF-NAT-MIB", "cnatConfStaticAddrMapStatus"),
        ("CISCO-IETF-NAT-MIB", "cnatConfDynAddressMapType"),
        ("CISCO-IETF-NAT-MIB", "cnatConfDynLocalAddrFrom"),
        ("CISCO-IETF-NAT-MIB", "cnatConfDynLocalAddrTo"),
        ("CISCO-IETF-NAT-MIB", "cnatConfDynLocalPortFrom"),
        ("CISCO-IETF-NAT-MIB", "cnatConfDynLocalPortTo"),
        ("CISCO-IETF-NAT-MIB", "cnatConfDynGlobalAddrFrom"),
        ("CISCO-IETF-NAT-MIB", "cnatConfDynGlobalAddrTo"),
        ("CISCO-IETF-NAT-MIB", "cnatConfDynGlobalPortFrom"),
        ("CISCO-IETF-NAT-MIB", "cnatConfDynGlobalPortTo"),
        ("CISCO-IETF-NAT-MIB", "cnatConfDynProtocol"),
        ("CISCO-IETF-NAT-MIB", "cnatConfDynAddrMapStorageType"),
        ("CISCO-IETF-NAT-MIB", "cnatConfDynAddrMapStatus"),
        ("CISCO-IETF-NAT-MIB", "cnatInterfaceRealm"),
        ("CISCO-IETF-NAT-MIB", "cnatInterfaceStorageType"),
        ("CISCO-IETF-NAT-MIB", "cnatInterfaceStatus"))
)
if mibBuilder.loadTexts:
    cnatConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnatConfigGroup.setDescription("A collection of configuration-related information required to support management of devices supporting NAT.")

cnatBindGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 3, 2, 2)
)
cnatBindGroup.setObjects(
      *(("CISCO-IETF-NAT-MIB", "cnatAddrBindNumberOfEntries"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrBindGlobalAddr"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrBindId"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrBindDirection"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrBindType"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrBindConfName"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrBindSessionCount"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrBindCurrentIdleTime"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrBindInTranslate"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrBindOutTranslate"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrPortBindNumberOfEntries"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrPortBindGlobalAddr"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrPortBindGlobalPort"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrPortBindId"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrPortBindDirection"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrPortBindType"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrPortBindConfName"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrPortBindSessionCount"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrPortBindCurrentIdleTime"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrPortBindInTranslate"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrPortBindOutTranslate"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionDirection"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionUpTime"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionProtocolType"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionOrigPrivateAddr"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionTransPrivateAddr"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionOrigPrivatePort"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionTransPrivatePort"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionOrigPublicAddr"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionTransPublicAddr"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionOrigPublicPort"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionTransPublicPort"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionCurrentIdletime"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionSecondBindId"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionInTranslate"),
        ("CISCO-IETF-NAT-MIB", "cnatSessionOutTranslate"))
)
if mibBuilder.loadTexts:
    cnatBindGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnatBindGroup.setDescription("A collection of BIND-related objects required to support management of devices supporting NAT.")

cnatStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 3, 2, 3)
)
cnatStatsGroup.setObjects(
      *(("CISCO-IETF-NAT-MIB", "cnatProtocolStatsInTranslate"),
        ("CISCO-IETF-NAT-MIB", "cnatProtocolStatsOutTranslate"),
        ("CISCO-IETF-NAT-MIB", "cnatProtocolStatsRejectCount"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrMapStatsInTranslate"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrMapStatsOutTranslate"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrMapStatsNoResource"),
        ("CISCO-IETF-NAT-MIB", "cnatAddrMapStatsAddrUsed"),
        ("CISCO-IETF-NAT-MIB", "cnatInterfacePktsIn"),
        ("CISCO-IETF-NAT-MIB", "cnatInterfacePktsOut"))
)
if mibBuilder.loadTexts:
    cnatStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnatStatsGroup.setDescription("A collection of NAT statistics related objects required to support troubleshooting/monitoring NAT operation.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoNatMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 77, 3, 1, 1)
)
ciscoNatMIBCompliance.setObjects(
      *(("CISCO-IETF-NAT-MIB", "cnatConfigGroup"),
        ("CISCO-IETF-NAT-MIB", "cnatBindGroup"))
)
if mibBuilder.loadTexts:
    ciscoNatMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNatMIBCompliance.setDescription("The compliance statement for devices running NAT.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-NAT-MIB",
    **{"NATProtocolType": NATProtocolType,
       "ciscoIetfNatMIB": ciscoIetfNatMIB,
       "ciscoNatMIBObjects": ciscoNatMIBObjects,
       "cnatConfig": cnatConfig,
       "cnatConfTable": cnatConfTable,
       "cnatConfEntry": cnatConfEntry,
       "cnatConfName": cnatConfName,
       "cnatConfServiceType": cnatConfServiceType,
       "cnatConfTimeoutIcmpIdle": cnatConfTimeoutIcmpIdle,
       "cnatConfTimeoutUdpIdle": cnatConfTimeoutUdpIdle,
       "cnatConfTimeoutTcpIdle": cnatConfTimeoutTcpIdle,
       "cnatConfTimeoutTcpNeg": cnatConfTimeoutTcpNeg,
       "cnatConfTimeoutOther": cnatConfTimeoutOther,
       "cnatConfMaxBindLeaseTime": cnatConfMaxBindLeaseTime,
       "cnatConfMaxBindIdleTime": cnatConfMaxBindIdleTime,
       "cnatConfStorageType": cnatConfStorageType,
       "cnatConfStatus": cnatConfStatus,
       "cnatConfStaticAddrMapTable": cnatConfStaticAddrMapTable,
       "cnatConfStaticAddrMapEntry": cnatConfStaticAddrMapEntry,
       "cnatConfStaticAddrMapName": cnatConfStaticAddrMapName,
       "cnatConfStaticAddrMapType": cnatConfStaticAddrMapType,
       "cnatConfStaticLocalAddrFrom": cnatConfStaticLocalAddrFrom,
       "cnatConfStaticLocalAddrTo": cnatConfStaticLocalAddrTo,
       "cnatConfStaticLocalPortFrom": cnatConfStaticLocalPortFrom,
       "cnatConfStaticLocalPortTo": cnatConfStaticLocalPortTo,
       "cnatConfStaticGlobalAddrFrom": cnatConfStaticGlobalAddrFrom,
       "cnatConfStaticGlobalAddrTo": cnatConfStaticGlobalAddrTo,
       "cnatConfStaticGlobalPortFrom": cnatConfStaticGlobalPortFrom,
       "cnatConfStaticGlobalPortTo": cnatConfStaticGlobalPortTo,
       "cnatConfStaticProtocol": cnatConfStaticProtocol,
       "cnatConfStaticAddrMapStorageType": cnatConfStaticAddrMapStorageType,
       "cnatConfStaticAddrMapStatus": cnatConfStaticAddrMapStatus,
       "cnatConfDynAddrMapTable": cnatConfDynAddrMapTable,
       "cnatConfDynAddrMapEntry": cnatConfDynAddrMapEntry,
       "cnatConfDynAddrMapName": cnatConfDynAddrMapName,
       "cnatConfDynAddressMapType": cnatConfDynAddressMapType,
       "cnatConfDynLocalAddrFrom": cnatConfDynLocalAddrFrom,
       "cnatConfDynLocalAddrTo": cnatConfDynLocalAddrTo,
       "cnatConfDynLocalPortFrom": cnatConfDynLocalPortFrom,
       "cnatConfDynLocalPortTo": cnatConfDynLocalPortTo,
       "cnatConfDynGlobalAddrFrom": cnatConfDynGlobalAddrFrom,
       "cnatConfDynGlobalAddrTo": cnatConfDynGlobalAddrTo,
       "cnatConfDynGlobalPortFrom": cnatConfDynGlobalPortFrom,
       "cnatConfDynGlobalPortTo": cnatConfDynGlobalPortTo,
       "cnatConfDynProtocol": cnatConfDynProtocol,
       "cnatConfDynAddrMapStorageType": cnatConfDynAddrMapStorageType,
       "cnatConfDynAddrMapStatus": cnatConfDynAddrMapStatus,
       "cnatInterfaceTable": cnatInterfaceTable,
       "cnatInterfaceEntry": cnatInterfaceEntry,
       "cnatInterfaceIndex": cnatInterfaceIndex,
       "cnatInterfaceRealm": cnatInterfaceRealm,
       "cnatInterfaceStorageType": cnatInterfaceStorageType,
       "cnatInterfaceStatus": cnatInterfaceStatus,
       "cnatBind": cnatBind,
       "cnatAddrBindNumberOfEntries": cnatAddrBindNumberOfEntries,
       "cnatAddrBindTable": cnatAddrBindTable,
       "cnatAddrBindEntry": cnatAddrBindEntry,
       "cnatAddrBindLocalAddr": cnatAddrBindLocalAddr,
       "cnatAddrBindGlobalAddr": cnatAddrBindGlobalAddr,
       "cnatAddrBindId": cnatAddrBindId,
       "cnatAddrBindDirection": cnatAddrBindDirection,
       "cnatAddrBindType": cnatAddrBindType,
       "cnatAddrBindConfName": cnatAddrBindConfName,
       "cnatAddrBindSessionCount": cnatAddrBindSessionCount,
       "cnatAddrBindCurrentIdleTime": cnatAddrBindCurrentIdleTime,
       "cnatAddrBindInTranslate": cnatAddrBindInTranslate,
       "cnatAddrBindOutTranslate": cnatAddrBindOutTranslate,
       "cnatAddrPortBindNumberOfEntries": cnatAddrPortBindNumberOfEntries,
       "cnatAddrPortBindTable": cnatAddrPortBindTable,
       "cnatAddrPortBindEntry": cnatAddrPortBindEntry,
       "cnatAddrPortBindLocalAddr": cnatAddrPortBindLocalAddr,
       "cnatAddrPortBindLocalPort": cnatAddrPortBindLocalPort,
       "cnatAddrPortBindProtocol": cnatAddrPortBindProtocol,
       "cnatAddrPortBindGlobalAddr": cnatAddrPortBindGlobalAddr,
       "cnatAddrPortBindGlobalPort": cnatAddrPortBindGlobalPort,
       "cnatAddrPortBindId": cnatAddrPortBindId,
       "cnatAddrPortBindDirection": cnatAddrPortBindDirection,
       "cnatAddrPortBindType": cnatAddrPortBindType,
       "cnatAddrPortBindConfName": cnatAddrPortBindConfName,
       "cnatAddrPortBindSessionCount": cnatAddrPortBindSessionCount,
       "cnatAddrPortBindCurrentIdleTime": cnatAddrPortBindCurrentIdleTime,
       "cnatAddrPortBindInTranslate": cnatAddrPortBindInTranslate,
       "cnatAddrPortBindOutTranslate": cnatAddrPortBindOutTranslate,
       "cnatSessionTable": cnatSessionTable,
       "cnatSessionEntry": cnatSessionEntry,
       "cnatSessionBindId": cnatSessionBindId,
       "cnatSessionId": cnatSessionId,
       "cnatSessionDirection": cnatSessionDirection,
       "cnatSessionUpTime": cnatSessionUpTime,
       "cnatSessionProtocolType": cnatSessionProtocolType,
       "cnatSessionOrigPrivateAddr": cnatSessionOrigPrivateAddr,
       "cnatSessionTransPrivateAddr": cnatSessionTransPrivateAddr,
       "cnatSessionOrigPrivatePort": cnatSessionOrigPrivatePort,
       "cnatSessionTransPrivatePort": cnatSessionTransPrivatePort,
       "cnatSessionOrigPublicAddr": cnatSessionOrigPublicAddr,
       "cnatSessionTransPublicAddr": cnatSessionTransPublicAddr,
       "cnatSessionOrigPublicPort": cnatSessionOrigPublicPort,
       "cnatSessionTransPublicPort": cnatSessionTransPublicPort,
       "cnatSessionCurrentIdletime": cnatSessionCurrentIdletime,
       "cnatSessionSecondBindId": cnatSessionSecondBindId,
       "cnatSessionInTranslate": cnatSessionInTranslate,
       "cnatSessionOutTranslate": cnatSessionOutTranslate,
       "cnatStatistics": cnatStatistics,
       "cnatProtocolStatsTable": cnatProtocolStatsTable,
       "cnatProtocolStatsEntry": cnatProtocolStatsEntry,
       "cnatProtocolStatsName": cnatProtocolStatsName,
       "cnatProtocolStatsInTranslate": cnatProtocolStatsInTranslate,
       "cnatProtocolStatsOutTranslate": cnatProtocolStatsOutTranslate,
       "cnatProtocolStatsRejectCount": cnatProtocolStatsRejectCount,
       "cnatAddrMapStatsTable": cnatAddrMapStatsTable,
       "cnatAddrMapStatsEntry": cnatAddrMapStatsEntry,
       "cnatAddrMapStatsConfName": cnatAddrMapStatsConfName,
       "cnatAddrMapStatsMapName": cnatAddrMapStatsMapName,
       "cnatAddrMapStatsInTranslate": cnatAddrMapStatsInTranslate,
       "cnatAddrMapStatsOutTranslate": cnatAddrMapStatsOutTranslate,
       "cnatAddrMapStatsNoResource": cnatAddrMapStatsNoResource,
       "cnatAddrMapStatsAddrUsed": cnatAddrMapStatsAddrUsed,
       "cnatInterfaceStatsTable": cnatInterfaceStatsTable,
       "cnatInterfaceStatsEntry": cnatInterfaceStatsEntry,
       "cnatInterfacePktsIn": cnatInterfacePktsIn,
       "cnatInterfacePktsOut": cnatInterfacePktsOut,
       "ciscoNatMIBNotificationPrefix": ciscoNatMIBNotificationPrefix,
       "ciscoNatMIBNotifications": ciscoNatMIBNotifications,
       "ciscoNatMIBConformance": ciscoNatMIBConformance,
       "ciscoNatMIBCompliances": ciscoNatMIBCompliances,
       "ciscoNatMIBCompliance": ciscoNatMIBCompliance,
       "ciscoNatMIBGroups": ciscoNatMIBGroups,
       "cnatConfigGroup": cnatConfigGroup,
       "cnatBindGroup": cnatBindGroup,
       "cnatStatsGroup": cnatStatsGroup}
)
