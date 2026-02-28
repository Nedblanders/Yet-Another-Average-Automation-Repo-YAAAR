# SNMP MIB module (NAT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\NAT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:52:42 2026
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

(InterfaceIndex,
 ifCounterDiscontinuityGroup,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifCounterDiscontinuityGroup",
    "ifIndex")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
    "InetAddressType",
    "InetPortNumber")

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

(VPNIdOrZero,) = mibBuilder.importSymbols(
    "VPN-TC-STD-MIB",
    "VPNIdOrZero")


# MODULE-IDENTITY

natMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 123)
)
if mibBuilder.loadTexts:
    natMIB.setRevisions(
        ("2013-04-26 00:00",
         "2005-03-21 00:00")
    )
if mibBuilder.loadTexts:
    natMIB.setLastUpdated("201304260000Z")
if mibBuilder.loadTexts:
    natMIB.setOrganization("IETF Behavior Engineering for Hindrance Avoidance (BEHAVE) Working Group")
if mibBuilder.loadTexts:
    natMIB.setContactInfo("Working Group Email: behave@ietf.org Simon Perreault Viagenie 246 Aberdeen Quebec, QC G1R 2E1 Canada Phone: +1 418 656 9254 Email: simon.perreault@viagenie.ca URI: http://viagenie.ca Tina Tsou Huawei Technologies (USA) 2330 Central Expressway Santa Clara, CA 95050 USA Phone: +1 408 330 4424 Email: tina.tsou.zouting@huawei.com Senthil Sivakumar Cisco Systems 7100-8 Kit Creek Road Research Triangle Park, North Carolina 27709 USA Phone: +1 919 392 5158 Email: ssenthil@cisco.com")
if mibBuilder.loadTexts:
    natMIB.setDescription("This MIB module defines the generic managed objects for NAT. Copyright (C) The Internet Society (2013). This version of this MIB module is part of RFC yyyy; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class NatProtocolType(TextualConvention, Integer32):
    status = "deprecated"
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
        *(("none", 1),
          ("other", 2),
          ("icmp", 3),
          ("udp", 4),
          ("tcp", 5))
    )

    if mibBuilder.loadTexts:
        description = "A list of protocols that support the network address translation. Inclusion of the values is not intended to imply that those protocols need to be supported. Any change in this TEXTUAL-CONVENTION should also be reflected in the definition of NatProtocolMap, which is a BITS representation of this."


class NatProtocolMap(TextualConvention, Bits):
    status = "deprecated"
    namedValues = NamedValues(
        *(("other", 0),
          ("icmp", 1),
          ("udp", 2),
          ("tcp", 3))
    )
    if mibBuilder.loadTexts:
        description = "A bitmap of protocol identifiers that support the network address translation. Any change in this TEXTUAL-CONVENTION should also be reflected in the definition of NatProtocolType."


class NatAddrMapId(TextualConvention, Unsigned32):
    status = "deprecated"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique id that is assigned to each address map by a NAT enabled device."


class NatBindIdOrZero(TextualConvention, Unsigned32):
    status = "deprecated"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique id that is assigned to each bind by a NAT enabled device. The bind id will be zero in the case of a Symmetric NAT."


class NatBindId(TextualConvention, Unsigned32):
    status = "deprecated"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique id that is assigned to each bind by a NAT enabled device."


class NatSessionId(TextualConvention, Unsigned32):
    status = "deprecated"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique id that is assigned to each session by a NAT enabled device."


class NatBindMode(TextualConvention, Integer32):
    status = "deprecated"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("addressBind", 1),
          ("addressPortBind", 2))
    )

    if mibBuilder.loadTexts:
        description = "An indication of whether the bind is an address bind or an address port bind."


class NatAssociationType(TextualConvention, Integer32):
    status = "deprecated"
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

    if mibBuilder.loadTexts:
        description = "An indication of whether the association is static or dynamic."


class NatTranslationEntity(TextualConvention, Bits):
    status = "deprecated"
    namedValues = NamedValues(
        *(("inboundSrcEndPoint", 0),
          ("outboundDstEndPoint", 1),
          ("inboundDstEndPoint", 2),
          ("outboundSrcEndPoint", 3))
    )
    if mibBuilder.loadTexts:
        description = "An indication of a) the direction of a session for which an address map entry, address bind or port bind is applicable, and b) the entity (source or destination) within the session that is subject to translation."


class ProtocolNumber(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A transport protocol number, from the 'protocol-numbers' IANA registry."


class NatPoolId(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique ID that is assigned to each pool."


class NatBehaviorType(TextualConvention, Integer32):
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
        *(("endpointIndependent", 0),
          ("addressDependent", 1),
          ("addressAndPortDependent", 2))
    )

    if mibBuilder.loadTexts:
        description = "Behavior type as described in [RFC4787] sections 4.1 and 5."


class NatPoolingType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("arbitrary", 0),
          ("paired", 1))
    )

    if mibBuilder.loadTexts:
        description = "Pooling type as described in [RFC4787] sections 4.1."


class VlanIndexOrZero(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "A value used to index per-VLAN tables: a value of 4095 is not permitted. A value of 0 indicates no index is present. If the value is between 1 and 4094 inclusive, it represents an IEEE 802.1Q VLAN-ID with global scope within a given bridged domain (see VlanId textual convention in [RFC4363]). If the value is greater than 4095, then it represents a VLAN with scope local to the particular agent, i.e., one without a global VLAN-ID assigned to it. Such VLANs are outside the scope of IEEE 802.1Q, but it is convenient to be able to manage them in the same way using this MIB."


class SubscriberIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique ID that is assigned to each subscriber."


class SubscriberIdentifierType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("null", 0),
          ("interfaces", 1),
          ("vlan", 2),
          ("vpn", 3),
          ("ipencaps", 4),
          ("other", 5))
    )

    if mibBuilder.loadTexts:
        description = "Type of additional classifying information used by the NAT to identify the subscriber from an incoming packet, when the packet source address is not sufficient to do so unambiguously. null(0) No additional information is needed. interfaces(1) A set of one or more ingress interface indexes specified by the [RFC2863] InterfaceIndex textual convention. vlan(2) An ingress VLAN index using the VlanIndexOrZero textual convention, which is the [RFC4363] VlanIndex textual convention modified for local use in this MIB. vpn(3) An ingress layer 3 VPN identifier using the [RFC4265] VPNIdOrZero textual convention. ipencaps(4) Incoming source address of an encapsulating IPv4 or IPv6 tunnel (e.g., IPv6 as used in DS-Lite, [RFC6333]) as defined by the InetAddressType and InetAddress textual conventions. other(5) The implementation supports other classifiers and/or combinations of classifier types. In the latter case the implementation MUST specify the semantics of the combination ('OR' or 'AND')."


class SubsInterfaceIdRowIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique ID that is assigned to each row in the natSubsInterfaceIdentifierTable."


# MIB Managed Objects in the order of their OIDs

_NatMIBNotifications_ObjectIdentity = ObjectIdentity
natMIBNotifications = _NatMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 123, 0)
)
_NatMIBObjects_ObjectIdentity = ObjectIdentity
natMIBObjects = _NatMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 123, 1)
)
_NatDefTimeouts_ObjectIdentity = ObjectIdentity
natDefTimeouts = _NatDefTimeouts_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 123, 1, 1)
)


class _NatBindDefIdleTimeout_Type(Unsigned32):
    """Custom type natBindDefIdleTimeout based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_NatBindDefIdleTimeout_Type.__name__ = "Unsigned32"
_NatBindDefIdleTimeout_Object = MibScalar
natBindDefIdleTimeout = _NatBindDefIdleTimeout_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 1, 1),
    _NatBindDefIdleTimeout_Type()
)
natBindDefIdleTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natBindDefIdleTimeout.setStatus("deprecated")
if mibBuilder.loadTexts:
    natBindDefIdleTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    natBindDefIdleTimeout.setDescription("The default Bind (Address Bind or Port Bind) idle timeout parameter. If the agent is capable of storing non-volatile configuration, then the value of this object must be restored after a re-initialization of the management system.")


class _NatUdpDefIdleTimeout_Type(Unsigned32):
    """Custom type natUdpDefIdleTimeout based on Unsigned32"""
    defaultValue = 300

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NatUdpDefIdleTimeout_Type.__name__ = "Unsigned32"
_NatUdpDefIdleTimeout_Object = MibScalar
natUdpDefIdleTimeout = _NatUdpDefIdleTimeout_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 1, 2),
    _NatUdpDefIdleTimeout_Type()
)
natUdpDefIdleTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natUdpDefIdleTimeout.setStatus("deprecated")
if mibBuilder.loadTexts:
    natUdpDefIdleTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    natUdpDefIdleTimeout.setDescription("The default UDP idle timeout parameter. If the agent is capable of storing non-volatile configuration, then the value of this object must be restored after a re-initialization of the management system.")


class _NatIcmpDefIdleTimeout_Type(Unsigned32):
    """Custom type natIcmpDefIdleTimeout based on Unsigned32"""
    defaultValue = 300

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NatIcmpDefIdleTimeout_Type.__name__ = "Unsigned32"
_NatIcmpDefIdleTimeout_Object = MibScalar
natIcmpDefIdleTimeout = _NatIcmpDefIdleTimeout_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 1, 3),
    _NatIcmpDefIdleTimeout_Type()
)
natIcmpDefIdleTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natIcmpDefIdleTimeout.setStatus("deprecated")
if mibBuilder.loadTexts:
    natIcmpDefIdleTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    natIcmpDefIdleTimeout.setDescription("The default ICMP idle timeout parameter. If the agent is capable of storing non-volatile configuration, then the value of this object must be restored after a re-initialization of the management system.")


class _NatOtherDefIdleTimeout_Type(Unsigned32):
    """Custom type natOtherDefIdleTimeout based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NatOtherDefIdleTimeout_Type.__name__ = "Unsigned32"
_NatOtherDefIdleTimeout_Object = MibScalar
natOtherDefIdleTimeout = _NatOtherDefIdleTimeout_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 1, 4),
    _NatOtherDefIdleTimeout_Type()
)
natOtherDefIdleTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natOtherDefIdleTimeout.setStatus("deprecated")
if mibBuilder.loadTexts:
    natOtherDefIdleTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    natOtherDefIdleTimeout.setDescription("The default idle timeout parameter for protocols represented by the value other (2) in NatProtocolType. If the agent is capable of storing non-volatile configuration, then the value of this object must be restored after a re-initialization of the management system.")


class _NatTcpDefIdleTimeout_Type(Unsigned32):
    """Custom type natTcpDefIdleTimeout based on Unsigned32"""
    defaultValue = 86400

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NatTcpDefIdleTimeout_Type.__name__ = "Unsigned32"
_NatTcpDefIdleTimeout_Object = MibScalar
natTcpDefIdleTimeout = _NatTcpDefIdleTimeout_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 1, 5),
    _NatTcpDefIdleTimeout_Type()
)
natTcpDefIdleTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natTcpDefIdleTimeout.setStatus("deprecated")
if mibBuilder.loadTexts:
    natTcpDefIdleTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    natTcpDefIdleTimeout.setDescription("The default time interval that a NAT session for an established TCP connection is allowed to remain valid without any activity on the TCP connection. If the agent is capable of storing non-volatile configuration, then the value of this object must be restored after a re-initialization of the management system.")


class _NatTcpDefNegTimeout_Type(Unsigned32):
    """Custom type natTcpDefNegTimeout based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NatTcpDefNegTimeout_Type.__name__ = "Unsigned32"
_NatTcpDefNegTimeout_Object = MibScalar
natTcpDefNegTimeout = _NatTcpDefNegTimeout_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 1, 6),
    _NatTcpDefNegTimeout_Type()
)
natTcpDefNegTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natTcpDefNegTimeout.setStatus("deprecated")
if mibBuilder.loadTexts:
    natTcpDefNegTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    natTcpDefNegTimeout.setDescription("The default time interval that a NAT session for a TCP connection that is not in the established state is allowed to remain valid without any activity on the TCP connection. If the agent is capable of storing non-volatile configuration, then the value of this object must be restored after a re-initialization of the management system.")
_NatNotifCtrl_ObjectIdentity = ObjectIdentity
natNotifCtrl = _NatNotifCtrl_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 123, 1, 2)
)


class _NatNotifThrottlingInterval_Type(Integer32):
    """Custom type natNotifThrottlingInterval based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(5, 3600),
    )


_NatNotifThrottlingInterval_Type.__name__ = "Integer32"
_NatNotifThrottlingInterval_Object = MibScalar
natNotifThrottlingInterval = _NatNotifThrottlingInterval_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 2, 1),
    _NatNotifThrottlingInterval_Type()
)
natNotifThrottlingInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natNotifThrottlingInterval.setStatus("deprecated")
if mibBuilder.loadTexts:
    natNotifThrottlingInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    natNotifThrottlingInterval.setDescription("This object controls the generation of the natPacketDiscard notification. If this object has a value of zero, then no natPacketDiscard notifications will be transmitted by the agent. If this object has a non-zero value, then the agent must not generate more than one natPacketDiscard 'notification-event' in the indicated period, where a 'notification-event' is the generation of a single notification PDU type to a list of notification destinations. If additional NAT packets are discarded within the throttling period, then notification-events for these changes must be suppressed by the agent until the current throttling period expires. If natNotifThrottlingInterval notification generation is enabled, the suggested default throttling period is 60 seconds, but generation of the natPacketDiscard notification should be disabled by default. If the agent is capable of storing non-volatile configuration, then the value of this object must be restored after a re-initialization of the management system. The actual transmission of notifications is controlled via the MIB modules in RFC 3413.")
_NatInterfaceTable_Object = MibTable
natInterfaceTable = _NatInterfaceTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 3)
)
if mibBuilder.loadTexts:
    natInterfaceTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    natInterfaceTable.setDescription("This table specifies the attributes for interfaces on a device supporting NAT function.")
_NatInterfaceEntry_Object = MibTableRow
natInterfaceEntry = _NatInterfaceEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 3, 1)
)
natInterfaceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    natInterfaceEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    natInterfaceEntry.setDescription("Each entry in the natInterfaceTable holds a set of parameters for an interface, instantiated by ifIndex. Therefore, the interface index must have been assigned, according to the applicable procedures, before it can be meaningfully used. Generally, this means that the interface must exist. When natStorageType is of type nonVolatile, however, this may reflect the configuration for an interface whose ifIndex has been assigned but for which the supporting implementation is not currently present.")


class _NatInterfaceRealm_Type(Integer32):
    """Custom type natInterfaceRealm based on Integer32"""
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


_NatInterfaceRealm_Type.__name__ = "Integer32"
_NatInterfaceRealm_Object = MibTableColumn
natInterfaceRealm = _NatInterfaceRealm_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 3, 1, 1),
    _NatInterfaceRealm_Type()
)
natInterfaceRealm.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natInterfaceRealm.setStatus("deprecated")
if mibBuilder.loadTexts:
    natInterfaceRealm.setDescription("This object identifies whether this interface is connected to the private or the public realm.")


class _NatInterfaceServiceType_Type(Bits):
    """Custom type natInterfaceServiceType based on Bits"""
    namedValues = NamedValues(
        *(("basicNat", 0),
          ("napt", 1),
          ("bidirectionalNat", 2),
          ("twiceNat", 3))
    )

_NatInterfaceServiceType_Type.__name__ = "Bits"
_NatInterfaceServiceType_Object = MibTableColumn
natInterfaceServiceType = _NatInterfaceServiceType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 3, 1, 2),
    _NatInterfaceServiceType_Type()
)
natInterfaceServiceType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natInterfaceServiceType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natInterfaceServiceType.setDescription("An indication of the direction in which new sessions are permitted and the extent of translation done within the IP and transport headers.")
_NatInterfaceInTranslates_Type = Counter64
_NatInterfaceInTranslates_Object = MibTableColumn
natInterfaceInTranslates = _NatInterfaceInTranslates_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 3, 1, 3),
    _NatInterfaceInTranslates_Type()
)
natInterfaceInTranslates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natInterfaceInTranslates.setStatus("deprecated")
if mibBuilder.loadTexts:
    natInterfaceInTranslates.setDescription("Number of packets received on this interface that were translated. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_NatInterfaceOutTranslates_Type = Counter64
_NatInterfaceOutTranslates_Object = MibTableColumn
natInterfaceOutTranslates = _NatInterfaceOutTranslates_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 3, 1, 4),
    _NatInterfaceOutTranslates_Type()
)
natInterfaceOutTranslates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natInterfaceOutTranslates.setStatus("deprecated")
if mibBuilder.loadTexts:
    natInterfaceOutTranslates.setDescription("Number of translated packets that were sent out this interface. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_NatInterfaceDiscards_Type = Counter64
_NatInterfaceDiscards_Object = MibTableColumn
natInterfaceDiscards = _NatInterfaceDiscards_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 3, 1, 5),
    _NatInterfaceDiscards_Type()
)
natInterfaceDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natInterfaceDiscards.setStatus("deprecated")
if mibBuilder.loadTexts:
    natInterfaceDiscards.setDescription("Number of packets that had to be rejected/dropped due to a lack of resources for this interface. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")


class _NatInterfaceStorageType_Type(StorageType):
    """Custom type natInterfaceStorageType based on StorageType"""
    defaultValue = 3


_NatInterfaceStorageType_Type.__name__ = "StorageType"
_NatInterfaceStorageType_Object = MibTableColumn
natInterfaceStorageType = _NatInterfaceStorageType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 3, 1, 6),
    _NatInterfaceStorageType_Type()
)
natInterfaceStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natInterfaceStorageType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natInterfaceStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    natInterfaceStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_NatInterfaceRowStatus_Type = RowStatus
_NatInterfaceRowStatus_Object = MibTableColumn
natInterfaceRowStatus = _NatInterfaceRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 3, 1, 7),
    _NatInterfaceRowStatus_Type()
)
natInterfaceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natInterfaceRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    natInterfaceRowStatus.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    natInterfaceRowStatus.setDescription("The status of this conceptual row. Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the natInterfaceRowStatus column is 'notReady'. In particular, a newly created row cannot be made active until the corresponding instance of natInterfaceServiceType has been set. None of the objects in this row may be modified while the value of this object is active(1).")
_NatAddrMapTable_Object = MibTable
natAddrMapTable = _NatAddrMapTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4)
)
if mibBuilder.loadTexts:
    natAddrMapTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapTable.setDescription("This table lists address map parameters for NAT.")
_NatAddrMapEntry_Object = MibTableRow
natAddrMapEntry = _NatAddrMapEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1)
)
natAddrMapEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "NAT-MIB", "natAddrMapIndex"),
)
if mibBuilder.loadTexts:
    natAddrMapEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapEntry.setDescription("This entry represents an address map to be used for NAT and contributes to the dynamic and/or static address mapping tables of the NAT device.")
_NatAddrMapIndex_Type = NatAddrMapId
_NatAddrMapIndex_Object = MibTableColumn
natAddrMapIndex = _NatAddrMapIndex_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 1),
    _NatAddrMapIndex_Type()
)
natAddrMapIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natAddrMapIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapIndex.setDescription("Along with ifIndex, this object uniquely identifies an entry in the natAddrMapTable. Address map entries are applied in the order specified by natAddrMapIndex.")


class _NatAddrMapName_Type(SnmpAdminString):
    """Custom type natAddrMapName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_NatAddrMapName_Type.__name__ = "SnmpAdminString"
_NatAddrMapName_Object = MibTableColumn
natAddrMapName = _NatAddrMapName_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 2),
    _NatAddrMapName_Type()
)
natAddrMapName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapName.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapName.setDescription("Name identifying all map entries in the table associated with the same interface. All map entries with the same ifIndex MUST have the same map name.")
_NatAddrMapEntryType_Type = NatAssociationType
_NatAddrMapEntryType_Object = MibTableColumn
natAddrMapEntryType = _NatAddrMapEntryType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 3),
    _NatAddrMapEntryType_Type()
)
natAddrMapEntryType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapEntryType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapEntryType.setDescription("This parameter can be used to set up static or dynamic address maps.")
_NatAddrMapTranslationEntity_Type = NatTranslationEntity
_NatAddrMapTranslationEntity_Object = MibTableColumn
natAddrMapTranslationEntity = _NatAddrMapTranslationEntity_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 4),
    _NatAddrMapTranslationEntity_Type()
)
natAddrMapTranslationEntity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapTranslationEntity.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapTranslationEntity.setDescription("The end-point entity (source or destination) in inbound or outbound sessions (i.e., first packets) that may be translated by an address map entry. Session direction (inbound or outbound) is derived from the direction of the first packet of a session traversing a NAT interface. NAT address (and Transport-ID) maps may be defined to effect inbound or outbound sessions. Traditionally, address maps for Basic NAT and NAPT are configured on a public interface for outbound sessions, effecting translation of source end-point. The value of this object must be set to outboundSrcEndPoint for those interfaces. Alternately, if address maps for Basic NAT and NAPT were to be configured on a private interface, the desired value for this object for the map entries would be inboundSrcEndPoint (i.e., effecting translation of source end-point for inbound sessions). If TwiceNAT were to be configured on a private interface, the desired value for this object for the map entries would be a bitmask of inboundSrcEndPoint and inboundDstEndPoint.")
_NatAddrMapLocalAddrType_Type = InetAddressType
_NatAddrMapLocalAddrType_Object = MibTableColumn
natAddrMapLocalAddrType = _NatAddrMapLocalAddrType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 5),
    _NatAddrMapLocalAddrType_Type()
)
natAddrMapLocalAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapLocalAddrType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapLocalAddrType.setDescription("This object specifies the address type used for natAddrMapLocalAddrFrom and natAddrMapLocalAddrTo.")
_NatAddrMapLocalAddrFrom_Type = InetAddress
_NatAddrMapLocalAddrFrom_Object = MibTableColumn
natAddrMapLocalAddrFrom = _NatAddrMapLocalAddrFrom_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 6),
    _NatAddrMapLocalAddrFrom_Type()
)
natAddrMapLocalAddrFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapLocalAddrFrom.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapLocalAddrFrom.setDescription("This object specifies the first IP address of the range of IP addresses mapped by this translation entry. The value of this object must be less than or equal to the value of the natAddrMapLocalAddrTo object. The type of this address is determined by the value of the natAddrMapLocalAddrType object.")
_NatAddrMapLocalAddrTo_Type = InetAddress
_NatAddrMapLocalAddrTo_Object = MibTableColumn
natAddrMapLocalAddrTo = _NatAddrMapLocalAddrTo_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 7),
    _NatAddrMapLocalAddrTo_Type()
)
natAddrMapLocalAddrTo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapLocalAddrTo.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapLocalAddrTo.setDescription("This object specifies the last IP address of the range of IP addresses mapped by this translation entry. If only a single address is being mapped, the value of this object is equal to the value of natAddrMapLocalAddrFrom. For a static NAT, the number of addresses in the range defined by natAddrMapLocalAddrFrom and natAddrMapLocalAddrTo must be equal to the number of addresses in the range defined by natAddrMapGlobalAddrFrom and natAddrMapGlobalAddrTo. The value of this object must be greater than or equal to the value of the natAddrMapLocalAddrFrom object. The type of this address is determined by the value of the natAddrMapLocalAddrType object.")


class _NatAddrMapLocalPortFrom_Type(InetPortNumber):
    """Custom type natAddrMapLocalPortFrom based on InetPortNumber"""
    defaultValue = 0


_NatAddrMapLocalPortFrom_Type.__name__ = "InetPortNumber"
_NatAddrMapLocalPortFrom_Object = MibTableColumn
natAddrMapLocalPortFrom = _NatAddrMapLocalPortFrom_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 8),
    _NatAddrMapLocalPortFrom_Type()
)
natAddrMapLocalPortFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapLocalPortFrom.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapLocalPortFrom.setDescription("If this conceptual row describes a Basic NAT address mapping, then the value of this object must be zero. If this conceptual row describes NAPT, then the value of this object specifies the first port number in the range of ports being mapped. The value of this object must be less than or equal to the value of the natAddrMapLocalPortTo object. If the translation specifies a single port, then the value of this object is equal to the value of natAddrMapLocalPortTo.")


class _NatAddrMapLocalPortTo_Type(InetPortNumber):
    """Custom type natAddrMapLocalPortTo based on InetPortNumber"""
    defaultValue = 0


_NatAddrMapLocalPortTo_Type.__name__ = "InetPortNumber"
_NatAddrMapLocalPortTo_Object = MibTableColumn
natAddrMapLocalPortTo = _NatAddrMapLocalPortTo_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 9),
    _NatAddrMapLocalPortTo_Type()
)
natAddrMapLocalPortTo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapLocalPortTo.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapLocalPortTo.setDescription("If this conceptual row describes a Basic NAT address mapping, then the value of this object must be zero. If this conceptual row describes NAPT, then the value of this object specifies the last port number in the range of ports being mapped. The value of this object must be greater than or equal to the value of the natAddrMapLocalPortFrom object. If the translation specifies a single port, then the value of this object is equal to the value of natAddrMapLocalPortFrom.")
_NatAddrMapGlobalAddrType_Type = InetAddressType
_NatAddrMapGlobalAddrType_Object = MibTableColumn
natAddrMapGlobalAddrType = _NatAddrMapGlobalAddrType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 10),
    _NatAddrMapGlobalAddrType_Type()
)
natAddrMapGlobalAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapGlobalAddrType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapGlobalAddrType.setDescription("This object specifies the address type used for natAddrMapGlobalAddrFrom and natAddrMapGlobalAddrTo.")
_NatAddrMapGlobalAddrFrom_Type = InetAddress
_NatAddrMapGlobalAddrFrom_Object = MibTableColumn
natAddrMapGlobalAddrFrom = _NatAddrMapGlobalAddrFrom_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 11),
    _NatAddrMapGlobalAddrFrom_Type()
)
natAddrMapGlobalAddrFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapGlobalAddrFrom.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapGlobalAddrFrom.setDescription("This object specifies the first IP address of the range of IP addresses being mapped to. The value of this object must be less than or equal to the value of the natAddrMapGlobalAddrTo object. The type of this address is determined by the value of the natAddrMapGlobalAddrType object.")
_NatAddrMapGlobalAddrTo_Type = InetAddress
_NatAddrMapGlobalAddrTo_Object = MibTableColumn
natAddrMapGlobalAddrTo = _NatAddrMapGlobalAddrTo_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 12),
    _NatAddrMapGlobalAddrTo_Type()
)
natAddrMapGlobalAddrTo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapGlobalAddrTo.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapGlobalAddrTo.setDescription("This object specifies the last IP address of the range of IP addresses being mapped to. If only a single address is being mapped to, the value of this object is equal to the value of natAddrMapGlobalAddrFrom. For a static NAT, the number of addresses in the range defined by natAddrMapGlobalAddrFrom and natAddrMapGlobalAddrTo must be equal to the number of addresses in the range defined by natAddrMapLocalAddrFrom and natAddrMapLocalAddrTo. The value of this object must be greater than or equal to the value of the natAddrMapGlobalAddrFrom object. The type of this address is determined by the value of the natAddrMapGlobalAddrType object.")


class _NatAddrMapGlobalPortFrom_Type(InetPortNumber):
    """Custom type natAddrMapGlobalPortFrom based on InetPortNumber"""
    defaultValue = 0


_NatAddrMapGlobalPortFrom_Type.__name__ = "InetPortNumber"
_NatAddrMapGlobalPortFrom_Object = MibTableColumn
natAddrMapGlobalPortFrom = _NatAddrMapGlobalPortFrom_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 13),
    _NatAddrMapGlobalPortFrom_Type()
)
natAddrMapGlobalPortFrom.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapGlobalPortFrom.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapGlobalPortFrom.setDescription("If this conceptual row describes a Basic NAT address mapping, then the value of this object must be zero. If this conceptual row describes NAPT, then the value of this object specifies the first port number in the range of ports being mapped to. The value of this object must be less than or equal to the value of the natAddrMapGlobalPortTo object. If the translation specifies a single port, then the value of this object is equal to the value natAddrMapGlobalPortTo.")


class _NatAddrMapGlobalPortTo_Type(InetPortNumber):
    """Custom type natAddrMapGlobalPortTo based on InetPortNumber"""
    defaultValue = 0


_NatAddrMapGlobalPortTo_Type.__name__ = "InetPortNumber"
_NatAddrMapGlobalPortTo_Object = MibTableColumn
natAddrMapGlobalPortTo = _NatAddrMapGlobalPortTo_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 14),
    _NatAddrMapGlobalPortTo_Type()
)
natAddrMapGlobalPortTo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapGlobalPortTo.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapGlobalPortTo.setDescription("If this conceptual row describes a Basic NAT address mapping, then the value of this object must be zero. If this conceptual row describes NAPT, then the value of this object specifies the last port number in the range of ports being mapped to. The value of this object must be greater than or equal to the value of the natAddrMapGlobalPortFrom object. If the translation specifies a single port, then the value of this object is equal to the value of natAddrMapGlobalPortFrom.")
_NatAddrMapProtocol_Type = NatProtocolMap
_NatAddrMapProtocol_Object = MibTableColumn
natAddrMapProtocol = _NatAddrMapProtocol_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 15),
    _NatAddrMapProtocol_Type()
)
natAddrMapProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapProtocol.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapProtocol.setDescription("This object specifies a bitmap of protocol identifiers.")
_NatAddrMapInTranslates_Type = Counter64
_NatAddrMapInTranslates_Object = MibTableColumn
natAddrMapInTranslates = _NatAddrMapInTranslates_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 16),
    _NatAddrMapInTranslates_Type()
)
natAddrMapInTranslates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrMapInTranslates.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapInTranslates.setDescription("The number of inbound packets pertaining to this address map entry that were translated. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_NatAddrMapOutTranslates_Type = Counter64
_NatAddrMapOutTranslates_Object = MibTableColumn
natAddrMapOutTranslates = _NatAddrMapOutTranslates_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 17),
    _NatAddrMapOutTranslates_Type()
)
natAddrMapOutTranslates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrMapOutTranslates.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapOutTranslates.setDescription("The number of outbound packets pertaining to this address map entry that were translated. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_NatAddrMapDiscards_Type = Counter64
_NatAddrMapDiscards_Object = MibTableColumn
natAddrMapDiscards = _NatAddrMapDiscards_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 18),
    _NatAddrMapDiscards_Type()
)
natAddrMapDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrMapDiscards.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapDiscards.setDescription("The number of packets pertaining to this address map entry that were dropped due to lack of addresses in the address pool identified by this address map. The value of this object must always be zero in case of static address map. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_NatAddrMapAddrUsed_Type = Gauge32
_NatAddrMapAddrUsed_Object = MibTableColumn
natAddrMapAddrUsed = _NatAddrMapAddrUsed_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 19),
    _NatAddrMapAddrUsed_Type()
)
natAddrMapAddrUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrMapAddrUsed.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapAddrUsed.setDescription("The number of addresses pertaining to this address map that are currently being used from the NAT pool. The value of this object must always be zero in the case of a static address map.")


class _NatAddrMapStorageType_Type(StorageType):
    """Custom type natAddrMapStorageType based on StorageType"""
    defaultValue = 3


_NatAddrMapStorageType_Type.__name__ = "StorageType"
_NatAddrMapStorageType_Object = MibTableColumn
natAddrMapStorageType = _NatAddrMapStorageType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 20),
    _NatAddrMapStorageType_Type()
)
natAddrMapStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapStorageType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    natAddrMapStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_NatAddrMapRowStatus_Type = RowStatus
_NatAddrMapRowStatus_Object = MibTableColumn
natAddrMapRowStatus = _NatAddrMapRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 4, 1, 21),
    _NatAddrMapRowStatus_Type()
)
natAddrMapRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natAddrMapRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrMapRowStatus.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    natAddrMapRowStatus.setDescription("The status of this conceptual row. Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the natAddrMapRowStatus column is 'notReady'. None of the objects in this row may be modified while the value of this object is active(1).")
_NatAddrBindNumberOfEntries_Type = Gauge32
_NatAddrBindNumberOfEntries_Object = MibScalar
natAddrBindNumberOfEntries = _NatAddrBindNumberOfEntries_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 5),
    _NatAddrBindNumberOfEntries_Type()
)
natAddrBindNumberOfEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrBindNumberOfEntries.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindNumberOfEntries.setDescription("This object maintains a count of the number of entries that currently exist in the natAddrBindTable.")
_NatAddrBindTable_Object = MibTable
natAddrBindTable = _NatAddrBindTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6)
)
if mibBuilder.loadTexts:
    natAddrBindTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindTable.setDescription("This table holds information about the currently active NAT BINDs.")
_NatAddrBindEntry_Object = MibTableRow
natAddrBindEntry = _NatAddrBindEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6, 1)
)
natAddrBindEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "NAT-MIB", "natAddrBindLocalAddrType"),
    (0, "NAT-MIB", "natAddrBindLocalAddr"),
)
if mibBuilder.loadTexts:
    natAddrBindEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindEntry.setDescription("Each entry in this table holds information about an active address BIND. These entries are lost upon agent restart. This row has indexing which may create variables with more than 128 subidentifiers. Implementers of this table must be careful not to create entries that would result in OIDs which exceed the 128 subidentifier limit. Otherwise, the information cannot be accessed using SNMPv1, SNMPv2c or SNMPv3.")
_NatAddrBindLocalAddrType_Type = InetAddressType
_NatAddrBindLocalAddrType_Object = MibTableColumn
natAddrBindLocalAddrType = _NatAddrBindLocalAddrType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6, 1, 1),
    _NatAddrBindLocalAddrType_Type()
)
natAddrBindLocalAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natAddrBindLocalAddrType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindLocalAddrType.setDescription("This object specifies the address type used for natAddrBindLocalAddr.")


class _NatAddrBindLocalAddr_Type(InetAddress):
    """Custom type natAddrBindLocalAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )


_NatAddrBindLocalAddr_Type.__name__ = "InetAddress"
_NatAddrBindLocalAddr_Object = MibTableColumn
natAddrBindLocalAddr = _NatAddrBindLocalAddr_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6, 1, 2),
    _NatAddrBindLocalAddr_Type()
)
natAddrBindLocalAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natAddrBindLocalAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindLocalAddr.setDescription("This object represents the private-realm specific network layer address, which maps to the public-realm address represented by natAddrBindGlobalAddr. The type of this address is determined by the value of the natAddrBindLocalAddrType object.")
_NatAddrBindGlobalAddrType_Type = InetAddressType
_NatAddrBindGlobalAddrType_Object = MibTableColumn
natAddrBindGlobalAddrType = _NatAddrBindGlobalAddrType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6, 1, 3),
    _NatAddrBindGlobalAddrType_Type()
)
natAddrBindGlobalAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrBindGlobalAddrType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindGlobalAddrType.setDescription("This object specifies the address type used for natAddrBindGlobalAddr.")
_NatAddrBindGlobalAddr_Type = InetAddress
_NatAddrBindGlobalAddr_Object = MibTableColumn
natAddrBindGlobalAddr = _NatAddrBindGlobalAddr_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6, 1, 4),
    _NatAddrBindGlobalAddr_Type()
)
natAddrBindGlobalAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrBindGlobalAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindGlobalAddr.setDescription("This object represents the public-realm network layer address that maps to the private-realm network layer address represented by natAddrBindLocalAddr. The type of this address is determined by the value of the natAddrBindGlobalAddrType object.")
_NatAddrBindId_Type = NatBindId
_NatAddrBindId_Object = MibTableColumn
natAddrBindId = _NatAddrBindId_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6, 1, 5),
    _NatAddrBindId_Type()
)
natAddrBindId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrBindId.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindId.setDescription("This object represents a bind id that is dynamically assigned to each bind by a NAT enabled device. Each bind is represented by a bind id that is unique across both, the natAddrBindTable and the natAddrPortBindTable.")
_NatAddrBindTranslationEntity_Type = NatTranslationEntity
_NatAddrBindTranslationEntity_Object = MibTableColumn
natAddrBindTranslationEntity = _NatAddrBindTranslationEntity_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6, 1, 6),
    _NatAddrBindTranslationEntity_Type()
)
natAddrBindTranslationEntity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrBindTranslationEntity.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindTranslationEntity.setDescription("This object represents the direction of sessions for which this bind is applicable and the endpoint entity (source or destination) within the sessions that is subject to translation using the BIND. Orientation of the bind can be a superset of translationEntity of the address map entry which forms the basis for this bind. For example, if the translationEntity of an address map entry is outboundSrcEndPoint, the translationEntity of a bind derived from this map entry may either be outboundSrcEndPoint or it may be bidirectional (a bitmask of outboundSrcEndPoint and inboundDstEndPoint).")
_NatAddrBindType_Type = NatAssociationType
_NatAddrBindType_Object = MibTableColumn
natAddrBindType = _NatAddrBindType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6, 1, 7),
    _NatAddrBindType_Type()
)
natAddrBindType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrBindType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindType.setDescription("This object indicates whether the bind is static or dynamic.")
_NatAddrBindMapIndex_Type = NatAddrMapId
_NatAddrBindMapIndex_Object = MibTableColumn
natAddrBindMapIndex = _NatAddrBindMapIndex_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6, 1, 8),
    _NatAddrBindMapIndex_Type()
)
natAddrBindMapIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrBindMapIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindMapIndex.setDescription("This object is a pointer to the natAddrMapTable entry (and the parameters of that entry) which was used in creating this BIND. This object, in conjunction with the ifIndex (which identifies a unique addrMapName) points to a unique entry in the natAddrMapTable.")
_NatAddrBindSessions_Type = Gauge32
_NatAddrBindSessions_Object = MibTableColumn
natAddrBindSessions = _NatAddrBindSessions_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6, 1, 9),
    _NatAddrBindSessions_Type()
)
natAddrBindSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrBindSessions.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindSessions.setDescription("Number of sessions currently using this BIND.")
_NatAddrBindMaxIdleTime_Type = TimeTicks
_NatAddrBindMaxIdleTime_Object = MibTableColumn
natAddrBindMaxIdleTime = _NatAddrBindMaxIdleTime_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6, 1, 10),
    _NatAddrBindMaxIdleTime_Type()
)
natAddrBindMaxIdleTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrBindMaxIdleTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindMaxIdleTime.setDescription("This object indicates the maximum time for which this bind can be idle with no sessions attached to it. The value of this object is of relevance only for dynamic NAT.")
_NatAddrBindCurrentIdleTime_Type = TimeTicks
_NatAddrBindCurrentIdleTime_Object = MibTableColumn
natAddrBindCurrentIdleTime = _NatAddrBindCurrentIdleTime_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6, 1, 11),
    _NatAddrBindCurrentIdleTime_Type()
)
natAddrBindCurrentIdleTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrBindCurrentIdleTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindCurrentIdleTime.setDescription("At any given instance, this object indicates the time that this bind has been idle without any sessions attached to it. The value of this object is of relevance only for dynamic NAT.")
_NatAddrBindInTranslates_Type = Counter64
_NatAddrBindInTranslates_Object = MibTableColumn
natAddrBindInTranslates = _NatAddrBindInTranslates_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6, 1, 12),
    _NatAddrBindInTranslates_Type()
)
natAddrBindInTranslates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrBindInTranslates.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindInTranslates.setDescription("The number of inbound packets that were successfully translated by using this bind entry. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_NatAddrBindOutTranslates_Type = Counter64
_NatAddrBindOutTranslates_Object = MibTableColumn
natAddrBindOutTranslates = _NatAddrBindOutTranslates_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 6, 1, 13),
    _NatAddrBindOutTranslates_Type()
)
natAddrBindOutTranslates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrBindOutTranslates.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrBindOutTranslates.setDescription("The number of outbound packets that were successfully translated using this bind entry. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_NatAddrPortBindNumberOfEntries_Type = Gauge32
_NatAddrPortBindNumberOfEntries_Object = MibScalar
natAddrPortBindNumberOfEntries = _NatAddrPortBindNumberOfEntries_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 7),
    _NatAddrPortBindNumberOfEntries_Type()
)
natAddrPortBindNumberOfEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrPortBindNumberOfEntries.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindNumberOfEntries.setDescription("This object maintains a count of the number of entries that currently exist in the natAddrPortBindTable.")
_NatAddrPortBindTable_Object = MibTable
natAddrPortBindTable = _NatAddrPortBindTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8)
)
if mibBuilder.loadTexts:
    natAddrPortBindTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindTable.setDescription("This table holds information about the currently active NAPT BINDs.")
_NatAddrPortBindEntry_Object = MibTableRow
natAddrPortBindEntry = _NatAddrPortBindEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1)
)
natAddrPortBindEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "NAT-MIB", "natAddrPortBindLocalAddrType"),
    (0, "NAT-MIB", "natAddrPortBindLocalAddr"),
    (0, "NAT-MIB", "natAddrPortBindLocalPort"),
    (0, "NAT-MIB", "natAddrPortBindProtocol"),
)
if mibBuilder.loadTexts:
    natAddrPortBindEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindEntry.setDescription("Each entry in the this table holds information about a NAPT bind that is currently active. These entries are lost upon agent restart. This row has indexing which may create variables with more than 128 subidentifiers. Implementers of this table must be careful not to create entries which would result in OIDs that exceed the 128 subidentifier limit. Otherwise, the information cannot be accessed using SNMPv1, SNMPv2c or SNMPv3.")
_NatAddrPortBindLocalAddrType_Type = InetAddressType
_NatAddrPortBindLocalAddrType_Object = MibTableColumn
natAddrPortBindLocalAddrType = _NatAddrPortBindLocalAddrType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 1),
    _NatAddrPortBindLocalAddrType_Type()
)
natAddrPortBindLocalAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natAddrPortBindLocalAddrType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindLocalAddrType.setDescription("This object specifies the address type used for natAddrPortBindLocalAddr.")


class _NatAddrPortBindLocalAddr_Type(InetAddress):
    """Custom type natAddrPortBindLocalAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )


_NatAddrPortBindLocalAddr_Type.__name__ = "InetAddress"
_NatAddrPortBindLocalAddr_Object = MibTableColumn
natAddrPortBindLocalAddr = _NatAddrPortBindLocalAddr_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 2),
    _NatAddrPortBindLocalAddr_Type()
)
natAddrPortBindLocalAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natAddrPortBindLocalAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindLocalAddr.setDescription("This object represents the private-realm specific network layer address which, in conjunction with natAddrPortBindLocalPort, maps to the public-realm network layer address and transport id represented by natAddrPortBindGlobalAddr and natAddrPortBindGlobalPort respectively. The type of this address is determined by the value of the natAddrPortBindLocalAddrType object.")
_NatAddrPortBindLocalPort_Type = InetPortNumber
_NatAddrPortBindLocalPort_Object = MibTableColumn
natAddrPortBindLocalPort = _NatAddrPortBindLocalPort_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 3),
    _NatAddrPortBindLocalPort_Type()
)
natAddrPortBindLocalPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natAddrPortBindLocalPort.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindLocalPort.setDescription("For a protocol value TCP or UDP, this object represents the private-realm specific port number. On the other hand, for ICMP a bind is created only for query/response type ICMP messages such as ICMP echo, Timestamp, and Information request messages, and this object represents the private-realm specific identifier in the ICMP message, as defined in RFC 792 for ICMPv4 and in RFC 2463 for ICMPv6. This object, together with natAddrPortBindProtocol, natAddrPortBindLocalAddrType, and natAddrPortBindLocalAddr, constitutes a session endpoint in the private realm. A bind entry binds a private realm specific endpoint to a public realm specific endpoint, as represented by the tuple of (natAddrPortBindGlobalPort, natAddrPortBindProtocol, natAddrPortBindGlobalAddrType, and natAddrPortBindGlobalAddr).")
_NatAddrPortBindProtocol_Type = NatProtocolType
_NatAddrPortBindProtocol_Object = MibTableColumn
natAddrPortBindProtocol = _NatAddrPortBindProtocol_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 4),
    _NatAddrPortBindProtocol_Type()
)
natAddrPortBindProtocol.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natAddrPortBindProtocol.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindProtocol.setDescription("This object specifies a protocol identifier. If the value of this object is none(1), then this bind entry applies to all IP traffic. Any other value of this object specifies the class of IP traffic to which this BIND applies.")
_NatAddrPortBindGlobalAddrType_Type = InetAddressType
_NatAddrPortBindGlobalAddrType_Object = MibTableColumn
natAddrPortBindGlobalAddrType = _NatAddrPortBindGlobalAddrType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 5),
    _NatAddrPortBindGlobalAddrType_Type()
)
natAddrPortBindGlobalAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrPortBindGlobalAddrType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindGlobalAddrType.setDescription("This object specifies the address type used for natAddrPortBindGlobalAddr.")
_NatAddrPortBindGlobalAddr_Type = InetAddress
_NatAddrPortBindGlobalAddr_Object = MibTableColumn
natAddrPortBindGlobalAddr = _NatAddrPortBindGlobalAddr_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 6),
    _NatAddrPortBindGlobalAddr_Type()
)
natAddrPortBindGlobalAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrPortBindGlobalAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindGlobalAddr.setDescription("This object represents the public-realm specific network layer address that, in conjunction with natAddrPortBindGlobalPort, maps to the private-realm network layer address and transport id represented by natAddrPortBindLocalAddr and natAddrPortBindLocalPort, respectively. The type of this address is determined by the value of the natAddrPortBindGlobalAddrType object.")
_NatAddrPortBindGlobalPort_Type = InetPortNumber
_NatAddrPortBindGlobalPort_Object = MibTableColumn
natAddrPortBindGlobalPort = _NatAddrPortBindGlobalPort_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 7),
    _NatAddrPortBindGlobalPort_Type()
)
natAddrPortBindGlobalPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrPortBindGlobalPort.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindGlobalPort.setDescription("For a protocol value TCP or UDP, this object represents the public-realm specific port number. On the other hand, for ICMP a bind is created only for query/response type ICMP messages such as ICMP echo, Timestamp, and Information request messages, and this object represents the public-realm specific identifier in the ICMP message, as defined in RFC 792 for ICMPv4 and in RFC 2463 for ICMPv6. This object, together with natAddrPortBindProtocol, natAddrPortBindGlobalAddrType, and natAddrPortBindGlobalAddr, constitutes a session endpoint in the public realm. A bind entry binds a public realm specific endpoint to a private realm specific endpoint, as represented by the tuple of (natAddrPortBindLocalPort, natAddrPortBindProtocol, natAddrPortBindLocalAddrType, and natAddrPortBindLocalAddr).")
_NatAddrPortBindId_Type = NatBindId
_NatAddrPortBindId_Object = MibTableColumn
natAddrPortBindId = _NatAddrPortBindId_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 8),
    _NatAddrPortBindId_Type()
)
natAddrPortBindId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrPortBindId.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindId.setDescription("This object represents a bind id that is dynamically assigned to each bind by a NAT enabled device. Each bind is represented by a unique bind id across both the natAddrBindTable and the natAddrPortBindTable.")
_NatAddrPortBindTranslationEntity_Type = NatTranslationEntity
_NatAddrPortBindTranslationEntity_Object = MibTableColumn
natAddrPortBindTranslationEntity = _NatAddrPortBindTranslationEntity_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 9),
    _NatAddrPortBindTranslationEntity_Type()
)
natAddrPortBindTranslationEntity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrPortBindTranslationEntity.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindTranslationEntity.setDescription("This object represents the direction of sessions for which this bind is applicable and the entity (source or destination) within the sessions that is subject to translation with the BIND. Orientation of the bind can be a superset of the translationEntity of the address map entry that forms the basis for this bind. For example, if the translationEntity of an address map entry is outboundSrcEndPoint, the translationEntity of a bind derived from this map entry may either be outboundSrcEndPoint or may be bidirectional (a bitmask of outboundSrcEndPoint and inboundDstEndPoint).")
_NatAddrPortBindType_Type = NatAssociationType
_NatAddrPortBindType_Object = MibTableColumn
natAddrPortBindType = _NatAddrPortBindType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 10),
    _NatAddrPortBindType_Type()
)
natAddrPortBindType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrPortBindType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindType.setDescription("This object indicates whether the bind is static or dynamic.")
_NatAddrPortBindMapIndex_Type = NatAddrMapId
_NatAddrPortBindMapIndex_Object = MibTableColumn
natAddrPortBindMapIndex = _NatAddrPortBindMapIndex_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 11),
    _NatAddrPortBindMapIndex_Type()
)
natAddrPortBindMapIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrPortBindMapIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindMapIndex.setDescription("This object is a pointer to the natAddrMapTable entry (and the parameters of that entry) used in creating this BIND. This object, in conjunction with the ifIndex (which identifies a unique addrMapName), points to a unique entry in the natAddrMapTable.")
_NatAddrPortBindSessions_Type = Gauge32
_NatAddrPortBindSessions_Object = MibTableColumn
natAddrPortBindSessions = _NatAddrPortBindSessions_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 12),
    _NatAddrPortBindSessions_Type()
)
natAddrPortBindSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrPortBindSessions.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindSessions.setDescription("Number of sessions currently using this BIND.")
_NatAddrPortBindMaxIdleTime_Type = TimeTicks
_NatAddrPortBindMaxIdleTime_Object = MibTableColumn
natAddrPortBindMaxIdleTime = _NatAddrPortBindMaxIdleTime_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 13),
    _NatAddrPortBindMaxIdleTime_Type()
)
natAddrPortBindMaxIdleTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrPortBindMaxIdleTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindMaxIdleTime.setDescription("This object indicates the maximum time for which this bind can be idle without any sessions attached to it. The value of this object is of relevance only for dynamic NAT.")
_NatAddrPortBindCurrentIdleTime_Type = TimeTicks
_NatAddrPortBindCurrentIdleTime_Object = MibTableColumn
natAddrPortBindCurrentIdleTime = _NatAddrPortBindCurrentIdleTime_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 14),
    _NatAddrPortBindCurrentIdleTime_Type()
)
natAddrPortBindCurrentIdleTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrPortBindCurrentIdleTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindCurrentIdleTime.setDescription("At any given instance, this object indicates the time that this bind has been idle without any sessions attached to it. The value of this object is of relevance only for dynamic NAT.")
_NatAddrPortBindInTranslates_Type = Counter64
_NatAddrPortBindInTranslates_Object = MibTableColumn
natAddrPortBindInTranslates = _NatAddrPortBindInTranslates_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 15),
    _NatAddrPortBindInTranslates_Type()
)
natAddrPortBindInTranslates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrPortBindInTranslates.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindInTranslates.setDescription("The number of inbound packets that were translated as per this bind entry. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_NatAddrPortBindOutTranslates_Type = Counter64
_NatAddrPortBindOutTranslates_Object = MibTableColumn
natAddrPortBindOutTranslates = _NatAddrPortBindOutTranslates_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 8, 1, 16),
    _NatAddrPortBindOutTranslates_Type()
)
natAddrPortBindOutTranslates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddrPortBindOutTranslates.setStatus("deprecated")
if mibBuilder.loadTexts:
    natAddrPortBindOutTranslates.setDescription("The number of outbound packets that were translated as per this bind entry. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_NatSessionTable_Object = MibTable
natSessionTable = _NatSessionTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9)
)
if mibBuilder.loadTexts:
    natSessionTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionTable.setDescription("The (conceptual) table containing one entry for each NAT session currently active on this NAT device.")
_NatSessionEntry_Object = MibTableRow
natSessionEntry = _NatSessionEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1)
)
natSessionEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "NAT-MIB", "natSessionIndex"),
)
if mibBuilder.loadTexts:
    natSessionEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionEntry.setDescription("An entry (conceptual row) containing information about an active NAT session on this NAT device. These entries are lost upon agent restart.")
_NatSessionIndex_Type = NatSessionId
_NatSessionIndex_Object = MibTableColumn
natSessionIndex = _NatSessionIndex_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 1),
    _NatSessionIndex_Type()
)
natSessionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natSessionIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionIndex.setDescription("The session ID for this NAT session.")
_NatSessionPrivateSrcEPBindId_Type = NatBindIdOrZero
_NatSessionPrivateSrcEPBindId_Object = MibTableColumn
natSessionPrivateSrcEPBindId = _NatSessionPrivateSrcEPBindId_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 2),
    _NatSessionPrivateSrcEPBindId_Type()
)
natSessionPrivateSrcEPBindId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionPrivateSrcEPBindId.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionPrivateSrcEPBindId.setDescription("The bind id associated between private and public source end points. In the case of Symmetric-NAT, this should be set to zero.")
_NatSessionPrivateSrcEPBindMode_Type = NatBindMode
_NatSessionPrivateSrcEPBindMode_Object = MibTableColumn
natSessionPrivateSrcEPBindMode = _NatSessionPrivateSrcEPBindMode_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 3),
    _NatSessionPrivateSrcEPBindMode_Type()
)
natSessionPrivateSrcEPBindMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionPrivateSrcEPBindMode.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionPrivateSrcEPBindMode.setDescription("This object indicates whether the bind indicated by the object natSessionPrivateSrcEPBindId is an address bind or an address port bind.")
_NatSessionPrivateDstEPBindId_Type = NatBindIdOrZero
_NatSessionPrivateDstEPBindId_Object = MibTableColumn
natSessionPrivateDstEPBindId = _NatSessionPrivateDstEPBindId_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 4),
    _NatSessionPrivateDstEPBindId_Type()
)
natSessionPrivateDstEPBindId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionPrivateDstEPBindId.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionPrivateDstEPBindId.setDescription("The bind id associated between private and public destination end points.")
_NatSessionPrivateDstEPBindMode_Type = NatBindMode
_NatSessionPrivateDstEPBindMode_Object = MibTableColumn
natSessionPrivateDstEPBindMode = _NatSessionPrivateDstEPBindMode_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 5),
    _NatSessionPrivateDstEPBindMode_Type()
)
natSessionPrivateDstEPBindMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionPrivateDstEPBindMode.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionPrivateDstEPBindMode.setDescription("This object indicates whether the bind indicated by the object natSessionPrivateDstEPBindId is an address bind or an address port bind.")


class _NatSessionDirection_Type(Integer32):
    """Custom type natSessionDirection based on Integer32"""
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


_NatSessionDirection_Type.__name__ = "Integer32"
_NatSessionDirection_Object = MibTableColumn
natSessionDirection = _NatSessionDirection_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 6),
    _NatSessionDirection_Type()
)
natSessionDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionDirection.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionDirection.setDescription("The direction of this session with respect to the local network. 'inbound' indicates that this session was initiated from the public network into the private network. 'outbound' indicates that this session was initiated from the private network into the public network.")
_NatSessionUpTime_Type = TimeTicks
_NatSessionUpTime_Object = MibTableColumn
natSessionUpTime = _NatSessionUpTime_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 7),
    _NatSessionUpTime_Type()
)
natSessionUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionUpTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionUpTime.setDescription("The up time of this session in one-hundredths of a second.")
_NatSessionAddrMapIndex_Type = NatAddrMapId
_NatSessionAddrMapIndex_Object = MibTableColumn
natSessionAddrMapIndex = _NatSessionAddrMapIndex_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 8),
    _NatSessionAddrMapIndex_Type()
)
natSessionAddrMapIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionAddrMapIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionAddrMapIndex.setDescription("This object is a pointer to the natAddrMapTable entry (and the parameters of that entry) used in creating this session. This object, in conjunction with the ifIndex (which identifies a unique addrMapName), points to a unique entry in the natAddrMapTable.")
_NatSessionProtocolType_Type = NatProtocolType
_NatSessionProtocolType_Object = MibTableColumn
natSessionProtocolType = _NatSessionProtocolType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 9),
    _NatSessionProtocolType_Type()
)
natSessionProtocolType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionProtocolType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionProtocolType.setDescription("The protocol type of this session.")
_NatSessionPrivateAddrType_Type = InetAddressType
_NatSessionPrivateAddrType_Object = MibTableColumn
natSessionPrivateAddrType = _NatSessionPrivateAddrType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 10),
    _NatSessionPrivateAddrType_Type()
)
natSessionPrivateAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionPrivateAddrType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionPrivateAddrType.setDescription("This object specifies the address type used for natSessionPrivateSrcAddr and natSessionPrivateDstAddr.")
_NatSessionPrivateSrcAddr_Type = InetAddress
_NatSessionPrivateSrcAddr_Object = MibTableColumn
natSessionPrivateSrcAddr = _NatSessionPrivateSrcAddr_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 11),
    _NatSessionPrivateSrcAddr_Type()
)
natSessionPrivateSrcAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionPrivateSrcAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionPrivateSrcAddr.setDescription("The source IP address of the session endpoint that lies in the private network. The value of this object must be zero only when the natSessionPrivateSrcEPBindId object has a zero value. When the value of this object is zero, the NAT session lookup will match any IP address to this field. The type of this address is determined by the value of the natSessionPrivateAddrType object.")
_NatSessionPrivateSrcPort_Type = InetPortNumber
_NatSessionPrivateSrcPort_Object = MibTableColumn
natSessionPrivateSrcPort = _NatSessionPrivateSrcPort_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 12),
    _NatSessionPrivateSrcPort_Type()
)
natSessionPrivateSrcPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionPrivateSrcPort.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionPrivateSrcPort.setDescription("When the value of protocol is TCP or UDP, this object represents the source port in the first packet of session while in private-realm. On the other hand, when the protocol is ICMP, a NAT session is created only for query/response type ICMP messages such as ICMP echo, Timestamp, and Information request messages, and this object represents the private-realm specific identifier in the ICMP message, as defined in RFC 792 for ICMPv4 and in RFC 2463 for ICMPv6. The value of this object must be zero when the natSessionPrivateSrcEPBindId object has zero value and value of natSessionPrivateSrcEPBindMode is addressPortBind(2). In such a case, the NAT session lookup will match any port number to this field. The value of this object must be zero when the object is not a representative field (SrcPort, DstPort, or ICMP identifier) of the session tuple in either the public realm or the private realm.")
_NatSessionPrivateDstAddr_Type = InetAddress
_NatSessionPrivateDstAddr_Object = MibTableColumn
natSessionPrivateDstAddr = _NatSessionPrivateDstAddr_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 13),
    _NatSessionPrivateDstAddr_Type()
)
natSessionPrivateDstAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionPrivateDstAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionPrivateDstAddr.setDescription("The destination IP address of the session endpoint that lies in the private network. The value of this object must be zero when the natSessionPrivateDstEPBindId object has a zero value. In such a scenario, the NAT session lookup will match any IP address to this field. The type of this address is determined by the value of the natSessionPrivateAddrType object.")
_NatSessionPrivateDstPort_Type = InetPortNumber
_NatSessionPrivateDstPort_Object = MibTableColumn
natSessionPrivateDstPort = _NatSessionPrivateDstPort_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 14),
    _NatSessionPrivateDstPort_Type()
)
natSessionPrivateDstPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionPrivateDstPort.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionPrivateDstPort.setDescription("When the value of protocol is TCP or UDP, this object represents the destination port in the first packet of session while in private-realm. On the other hand, when the protocol is ICMP, this object is not relevant and should be set to zero. The value of this object must be zero when the natSessionPrivateDstEPBindId object has a zero value and natSessionPrivateDstEPBindMode is set to addressPortBind(2). In such a case, the NAT session lookup will match any port number to this field. The value of this object must be zero when the object is not a representative field (SrcPort, DstPort, or ICMP identifier) of the session tuple in either the public realm or the private realm.")
_NatSessionPublicAddrType_Type = InetAddressType
_NatSessionPublicAddrType_Object = MibTableColumn
natSessionPublicAddrType = _NatSessionPublicAddrType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 15),
    _NatSessionPublicAddrType_Type()
)
natSessionPublicAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionPublicAddrType.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionPublicAddrType.setDescription("This object specifies the address type used for natSessionPublicSrcAddr and natSessionPublicDstAddr.")
_NatSessionPublicSrcAddr_Type = InetAddress
_NatSessionPublicSrcAddr_Object = MibTableColumn
natSessionPublicSrcAddr = _NatSessionPublicSrcAddr_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 16),
    _NatSessionPublicSrcAddr_Type()
)
natSessionPublicSrcAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionPublicSrcAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionPublicSrcAddr.setDescription("The source IP address of the session endpoint that lies in the public network. The value of this object must be zero when the natSessionPrivateSrcEPBindId object has a zero value. In such a scenario, the NAT session lookup will match any IP address to this field. The type of this address is determined by the value of the natSessionPublicAddrType object.")
_NatSessionPublicSrcPort_Type = InetPortNumber
_NatSessionPublicSrcPort_Object = MibTableColumn
natSessionPublicSrcPort = _NatSessionPublicSrcPort_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 17),
    _NatSessionPublicSrcPort_Type()
)
natSessionPublicSrcPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionPublicSrcPort.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionPublicSrcPort.setDescription("When the value of protocol is TCP or UDP, this object represents the source port in the first packet of session while in public-realm. On the other hand, when protocol is ICMP, a NAT session is created only for query/response type ICMP messages such as ICMP echo, Timestamp, and Information request messages, and this object represents the public-realm specific identifier in the ICMP message, as defined in RFC 792 for ICMPv4 and in RFC 2463 for ICMPv6. The value of this object must be zero when the natSessionPrivateSrcEPBindId object has a zero value and natSessionPrivateSrcEPBindMode is set to addressPortBind(2). In such a scenario, the NAT session lookup will match any port number to this field. The value of this object must be zero when the object is not a representative field (SrcPort, DstPort or ICMP identifier) of the session tuple in either the public realm or the private realm.")
_NatSessionPublicDstAddr_Type = InetAddress
_NatSessionPublicDstAddr_Object = MibTableColumn
natSessionPublicDstAddr = _NatSessionPublicDstAddr_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 18),
    _NatSessionPublicDstAddr_Type()
)
natSessionPublicDstAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionPublicDstAddr.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionPublicDstAddr.setDescription("The destination IP address of the session endpoint that lies in the public network. The value of this object must be non-zero when the natSessionPrivateDstEPBindId object has a non-zero value. If the value of this object and the corresponding natSessionPrivateDstEPBindId object value is zero, then the NAT session lookup will match any IP address to this field. The type of this address is determined by the value of the natSessionPublicAddrType object.")
_NatSessionPublicDstPort_Type = InetPortNumber
_NatSessionPublicDstPort_Object = MibTableColumn
natSessionPublicDstPort = _NatSessionPublicDstPort_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 19),
    _NatSessionPublicDstPort_Type()
)
natSessionPublicDstPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionPublicDstPort.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionPublicDstPort.setDescription("When the value of protocol is TCP or UDP, this object represents the destination port in the first packet of session while in public-realm. On the other hand, when the protocol is ICMP, this object is not relevant for translation and should be zero. The value of this object must be zero when the natSessionPrivateDstEPBindId object has a zero value and natSessionPrivateDstEPBindMode is addressPortBind(2). In such a scenario, the NAT session lookup will match any port number to this field. The value of this object must be zero when the object is not a representative field (SrcPort, DstPort, or ICMP identifier) of the session tuple in either the public realm or the private realm.")
_NatSessionMaxIdleTime_Type = TimeTicks
_NatSessionMaxIdleTime_Object = MibTableColumn
natSessionMaxIdleTime = _NatSessionMaxIdleTime_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 20),
    _NatSessionMaxIdleTime_Type()
)
natSessionMaxIdleTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionMaxIdleTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionMaxIdleTime.setDescription("The max time for which this session can be idle without detecting a packet.")
_NatSessionCurrentIdleTime_Type = TimeTicks
_NatSessionCurrentIdleTime_Object = MibTableColumn
natSessionCurrentIdleTime = _NatSessionCurrentIdleTime_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 21),
    _NatSessionCurrentIdleTime_Type()
)
natSessionCurrentIdleTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionCurrentIdleTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionCurrentIdleTime.setDescription("The time since a packet belonging to this session was last detected.")
_NatSessionInTranslates_Type = Counter64
_NatSessionInTranslates_Object = MibTableColumn
natSessionInTranslates = _NatSessionInTranslates_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 22),
    _NatSessionInTranslates_Type()
)
natSessionInTranslates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionInTranslates.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionInTranslates.setDescription("The number of inbound packets that were translated for this session. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_NatSessionOutTranslates_Type = Counter64
_NatSessionOutTranslates_Object = MibTableColumn
natSessionOutTranslates = _NatSessionOutTranslates_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 9, 1, 23),
    _NatSessionOutTranslates_Type()
)
natSessionOutTranslates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSessionOutTranslates.setStatus("deprecated")
if mibBuilder.loadTexts:
    natSessionOutTranslates.setDescription("The number of outbound packets that were translated for this session. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_NatProtocolTable_Object = MibTable
natProtocolTable = _NatProtocolTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 10)
)
if mibBuilder.loadTexts:
    natProtocolTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    natProtocolTable.setDescription("The (conceptual) table containing per protocol NAT statistics.")
_NatProtocolEntry_Object = MibTableRow
natProtocolEntry = _NatProtocolEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 10, 1)
)
natProtocolEntry.setIndexNames(
    (0, "NAT-MIB", "natProtocol"),
)
if mibBuilder.loadTexts:
    natProtocolEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    natProtocolEntry.setDescription("An entry (conceptual row) containing NAT statistics pertaining to a particular protocol.")
_NatProtocol_Type = NatProtocolType
_NatProtocol_Object = MibTableColumn
natProtocol = _NatProtocol_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 10, 1, 1),
    _NatProtocol_Type()
)
natProtocol.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natProtocol.setStatus("deprecated")
if mibBuilder.loadTexts:
    natProtocol.setDescription("This object represents the protocol pertaining to which parameters are reported.")
_NatProtocolInTranslates_Type = Counter64
_NatProtocolInTranslates_Object = MibTableColumn
natProtocolInTranslates = _NatProtocolInTranslates_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 10, 1, 2),
    _NatProtocolInTranslates_Type()
)
natProtocolInTranslates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natProtocolInTranslates.setStatus("deprecated")
if mibBuilder.loadTexts:
    natProtocolInTranslates.setDescription("The number of inbound packets pertaining to the protocol identified by natProtocol that underwent NAT. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_NatProtocolOutTranslates_Type = Counter64
_NatProtocolOutTranslates_Object = MibTableColumn
natProtocolOutTranslates = _NatProtocolOutTranslates_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 10, 1, 3),
    _NatProtocolOutTranslates_Type()
)
natProtocolOutTranslates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natProtocolOutTranslates.setStatus("deprecated")
if mibBuilder.loadTexts:
    natProtocolOutTranslates.setDescription("The number of outbound packets pertaining to the protocol identified by natProtocol that underwent NAT. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_NatProtocolDiscards_Type = Counter64
_NatProtocolDiscards_Object = MibTableColumn
natProtocolDiscards = _NatProtocolDiscards_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 10, 1, 4),
    _NatProtocolDiscards_Type()
)
natProtocolDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natProtocolDiscards.setStatus("deprecated")
if mibBuilder.loadTexts:
    natProtocolDiscards.setDescription("The number of packets pertaining to the protocol identified by natProtocol that had to be rejected/dropped due to lack of resources. These rejections could be due to session timeout, resource unavailability, lack of address space, etc. Discontinuities in the value of this counter can occur at reinitialization of the management system and at other times, as indicated by the value of ifCounterDiscontinuityTime on the relevant interface.")
_NatInstanceTable_Object = MibTable
natInstanceTable = _NatInstanceTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 11)
)
if mibBuilder.loadTexts:
    natInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    natInstanceTable.setDescription("Table of NAT instances.")
_NatInstanceEntry_Object = MibTableRow
natInstanceEntry = _NatInstanceEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 11, 1)
)
natInstanceEntry.setIndexNames(
    (0, "NAT-MIB", "natInstanceIndex"),
)
if mibBuilder.loadTexts:
    natInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    natInstanceEntry.setDescription("Objects related to a single NAT instance.")
_NatInstanceIndex_Type = Unsigned32
_NatInstanceIndex_Object = MibTableColumn
natInstanceIndex = _NatInstanceIndex_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 11, 1, 1),
    _NatInstanceIndex_Type()
)
natInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    natInstanceIndex.setDescription("NAT instance index. Semantics of this number are implementation-specific. This object is used as an index for many tables defined below.")


class _NatInstanceAlias_Type(DisplayString):
    """Custom type natInstanceAlias based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_NatInstanceAlias_Type.__name__ = "DisplayString"
_NatInstanceAlias_Object = MibTableColumn
natInstanceAlias = _NatInstanceAlias_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 11, 1, 2),
    _NatInstanceAlias_Type()
)
natInstanceAlias.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natInstanceAlias.setStatus("current")
if mibBuilder.loadTexts:
    natInstanceAlias.setDescription("This object is an 'alias' name for the NAT instance as specified by a network manager, and provides a non-volatile 'handle' for the instance. On the first instantiation of a NAT instance, the value of natInstanceAlias associated with that instance is the zero-length string. As and when a value is written into an instance of natInstanceAlias through a network management set operation, then the agent must retain the supplied value in this obejct instance associated with the same interface for as long as that NAT instance remains instantiated, including across all re-initializations/reboots of the network management system, including those which result in a change of the interface's natInstanceIndex value. An example of the value which a network manager might store in this object for a NAT instance is the name/identifier of the interface that brings in internal traffic for this NAT instance or the name of the VRF for internal traffic. An agent may choose to provide read-only access if the agent itself assigns an identifier for the NAT instance. An agent which supports write access to this object is required to keep the value in non-valite storage, but it may limit the length of new values depending on how much storage is already occupied by the current values for other NAT instances.")
_NatCounters_ObjectIdentity = ObjectIdentity
natCounters = _NatCounters_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 123, 1, 12)
)
_NatCountersTable_Object = MibTable
natCountersTable = _NatCountersTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 1)
)
if mibBuilder.loadTexts:
    natCountersTable.setStatus("current")
if mibBuilder.loadTexts:
    natCountersTable.setDescription("Table of counters of a NAT instance. The counters are global across L4 protocols.")
_NatCountersEntry_Object = MibTableRow
natCountersEntry = _NatCountersEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 1, 1)
)
natCountersEntry.setIndexNames(
    (0, "NAT-MIB", "natInstanceIndex"),
)
if mibBuilder.loadTexts:
    natCountersEntry.setStatus("current")
if mibBuilder.loadTexts:
    natCountersEntry.setDescription("Counters related to a single NAT instance.")
_NatTranslations_Type = Counter64
_NatTranslations_Object = MibTableColumn
natTranslations = _NatTranslations_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 1, 1, 1),
    _NatTranslations_Type()
)
natTranslations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natTranslations.setStatus("current")
if mibBuilder.loadTexts:
    natTranslations.setDescription("The number of packets translated.")
_NatOutOfPortErrors_Type = Counter64
_NatOutOfPortErrors_Object = MibTableColumn
natOutOfPortErrors = _NatOutOfPortErrors_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 1, 1, 2),
    _NatOutOfPortErrors_Type()
)
natOutOfPortErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natOutOfPortErrors.setStatus("current")
if mibBuilder.loadTexts:
    natOutOfPortErrors.setDescription("The number of packets not translated because no external port was available, excluding quota limitations.")
_NatResourceErrors_Type = Counter64
_NatResourceErrors_Object = MibTableColumn
natResourceErrors = _NatResourceErrors_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 1, 1, 3),
    _NatResourceErrors_Type()
)
natResourceErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natResourceErrors.setStatus("current")
if mibBuilder.loadTexts:
    natResourceErrors.setDescription("The number of packets not translated because of resource constraints (excluding out-of-ports error and quota drops).")
_NatQuotaDrops_Type = Counter64
_NatQuotaDrops_Object = MibTableColumn
natQuotaDrops = _NatQuotaDrops_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 1, 1, 4),
    _NatQuotaDrops_Type()
)
natQuotaDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natQuotaDrops.setStatus("current")
if mibBuilder.loadTexts:
    natQuotaDrops.setDescription("The number of incoming packets not translated because of quota limitations. Quotas include absolute limits as well as limits on rate of allocation.")
_NatMappingCreations_Type = Counter64
_NatMappingCreations_Object = MibTableColumn
natMappingCreations = _NatMappingCreations_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 1, 1, 5),
    _NatMappingCreations_Type()
)
natMappingCreations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMappingCreations.setStatus("current")
if mibBuilder.loadTexts:
    natMappingCreations.setDescription("Number of mapping creations. This includes static mappings.")
_NatMappingRemovals_Type = Counter64
_NatMappingRemovals_Object = MibTableColumn
natMappingRemovals = _NatMappingRemovals_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 1, 1, 6),
    _NatMappingRemovals_Type()
)
natMappingRemovals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMappingRemovals.setStatus("current")
if mibBuilder.loadTexts:
    natMappingRemovals.setDescription("Number of mapping removals. This includes static mappings.")
_NatAddressMappingCreations_Type = Counter64
_NatAddressMappingCreations_Object = MibTableColumn
natAddressMappingCreations = _NatAddressMappingCreations_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 1, 1, 7),
    _NatAddressMappingCreations_Type()
)
natAddressMappingCreations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddressMappingCreations.setStatus("current")
if mibBuilder.loadTexts:
    natAddressMappingCreations.setDescription("Number of address mapping creations. This includes static mappings.")
_NatAddressMappingRemovals_Type = Counter64
_NatAddressMappingRemovals_Object = MibTableColumn
natAddressMappingRemovals = _NatAddressMappingRemovals_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 1, 1, 8),
    _NatAddressMappingRemovals_Type()
)
natAddressMappingRemovals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natAddressMappingRemovals.setStatus("current")
if mibBuilder.loadTexts:
    natAddressMappingRemovals.setDescription("Number of address mapping removals. This includes static mappings. The number of active mappings is equal to natAddressMappingCreations - natAddressMappingRemovals.")
_NatL4ProtocolTable_Object = MibTable
natL4ProtocolTable = _NatL4ProtocolTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 2)
)
if mibBuilder.loadTexts:
    natL4ProtocolTable.setStatus("current")
if mibBuilder.loadTexts:
    natL4ProtocolTable.setDescription("Table of protocols with per-protocol counters.")
_NatL4ProtocolEntry_Object = MibTableRow
natL4ProtocolEntry = _NatL4ProtocolEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 2, 1)
)
natL4ProtocolEntry.setIndexNames(
    (0, "NAT-MIB", "natInstanceIndex"),
    (0, "NAT-MIB", "natL4ProtocolNumber"),
)
if mibBuilder.loadTexts:
    natL4ProtocolEntry.setStatus("current")
if mibBuilder.loadTexts:
    natL4ProtocolEntry.setDescription("Per-protocol counters.")
_NatL4ProtocolNumber_Type = ProtocolNumber
_NatL4ProtocolNumber_Object = MibTableColumn
natL4ProtocolNumber = _NatL4ProtocolNumber_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 2, 1, 1),
    _NatL4ProtocolNumber_Type()
)
natL4ProtocolNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natL4ProtocolNumber.setStatus("current")
if mibBuilder.loadTexts:
    natL4ProtocolNumber.setDescription("Counters in this conceptual row apply to packets using the transport protocol identified by this object's value.")
_NatL4ProtocolTranslations_Type = Counter64
_NatL4ProtocolTranslations_Object = MibTableColumn
natL4ProtocolTranslations = _NatL4ProtocolTranslations_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 2, 1, 2),
    _NatL4ProtocolTranslations_Type()
)
natL4ProtocolTranslations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natL4ProtocolTranslations.setStatus("current")
if mibBuilder.loadTexts:
    natL4ProtocolTranslations.setDescription("The number of packets translated.")
_NatL4ProtocolOutOfPortErrors_Type = Counter64
_NatL4ProtocolOutOfPortErrors_Object = MibTableColumn
natL4ProtocolOutOfPortErrors = _NatL4ProtocolOutOfPortErrors_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 2, 1, 3),
    _NatL4ProtocolOutOfPortErrors_Type()
)
natL4ProtocolOutOfPortErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natL4ProtocolOutOfPortErrors.setStatus("current")
if mibBuilder.loadTexts:
    natL4ProtocolOutOfPortErrors.setDescription("The number of packets not translated because no external port was available.")
_NatL4ProtocolResourceErrors_Type = Counter64
_NatL4ProtocolResourceErrors_Object = MibTableColumn
natL4ProtocolResourceErrors = _NatL4ProtocolResourceErrors_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 2, 1, 4),
    _NatL4ProtocolResourceErrors_Type()
)
natL4ProtocolResourceErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natL4ProtocolResourceErrors.setStatus("current")
if mibBuilder.loadTexts:
    natL4ProtocolResourceErrors.setDescription("The number of packets not translated because of resource constraints (excluding out-of-ports errors and quota drops).")
_NatL4ProtocolQuotaDrops_Type = Counter64
_NatL4ProtocolQuotaDrops_Object = MibTableColumn
natL4ProtocolQuotaDrops = _NatL4ProtocolQuotaDrops_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 2, 1, 5),
    _NatL4ProtocolQuotaDrops_Type()
)
natL4ProtocolQuotaDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natL4ProtocolQuotaDrops.setStatus("current")
if mibBuilder.loadTexts:
    natL4ProtocolQuotaDrops.setDescription("The number of incoming packets not translated because of exceeded quotas. Quotas include absolute limits as well as limits on rate of allocation.")
_NatL4ProtocolMappingCreations_Type = Counter64
_NatL4ProtocolMappingCreations_Object = MibTableColumn
natL4ProtocolMappingCreations = _NatL4ProtocolMappingCreations_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 2, 1, 6),
    _NatL4ProtocolMappingCreations_Type()
)
natL4ProtocolMappingCreations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natL4ProtocolMappingCreations.setStatus("current")
if mibBuilder.loadTexts:
    natL4ProtocolMappingCreations.setDescription("Number of mapping creations. This includes static mappings.")
_NatL4ProtocolMappingRemovals_Type = Counter64
_NatL4ProtocolMappingRemovals_Object = MibTableColumn
natL4ProtocolMappingRemovals = _NatL4ProtocolMappingRemovals_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 12, 2, 1, 7),
    _NatL4ProtocolMappingRemovals_Type()
)
natL4ProtocolMappingRemovals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natL4ProtocolMappingRemovals.setStatus("current")
if mibBuilder.loadTexts:
    natL4ProtocolMappingRemovals.setDescription("Number of mapping removals. This includes static mappings. The number of active mappings is equal to natL4ProtocolMappingCreations - natL4ProtocolMappingRemovals.")
_NatLimitsTable_Object = MibTable
natLimitsTable = _NatLimitsTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 13)
)
if mibBuilder.loadTexts:
    natLimitsTable.setStatus("current")
if mibBuilder.loadTexts:
    natLimitsTable.setDescription("Table of limits for a NAT instance.")
_NatLimitsEntry_Object = MibTableRow
natLimitsEntry = _NatLimitsEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 13, 1)
)
natLimitsEntry.setIndexNames(
    (0, "NAT-MIB", "natInstanceIndex"),
)
if mibBuilder.loadTexts:
    natLimitsEntry.setStatus("current")
if mibBuilder.loadTexts:
    natLimitsEntry.setDescription("Limit related to a single NAT instance.")
_NatLimitMappings_Type = Unsigned32
_NatLimitMappings_Object = MibTableColumn
natLimitMappings = _NatLimitMappings_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 13, 1, 1),
    _NatLimitMappings_Type()
)
natLimitMappings.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natLimitMappings.setStatus("current")
if mibBuilder.loadTexts:
    natLimitMappings.setDescription("Global limit on the total number of mappings. Zero means unlimited.")
_NatMappingsNotifyThreshold_Type = Unsigned32
_NatMappingsNotifyThreshold_Object = MibTableColumn
natMappingsNotifyThreshold = _NatMappingsNotifyThreshold_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 13, 1, 2),
    _NatMappingsNotifyThreshold_Type()
)
natMappingsNotifyThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natMappingsNotifyThreshold.setStatus("current")
if mibBuilder.loadTexts:
    natMappingsNotifyThreshold.setDescription("See natNotifMappings.")
_NatLimitAddressMappings_Type = Unsigned32
_NatLimitAddressMappings_Object = MibTableColumn
natLimitAddressMappings = _NatLimitAddressMappings_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 13, 1, 3),
    _NatLimitAddressMappings_Type()
)
natLimitAddressMappings.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natLimitAddressMappings.setStatus("current")
if mibBuilder.loadTexts:
    natLimitAddressMappings.setDescription("Global limit on the total number of internal-to-external address mappings. Zero means unlimited. This limit is only applicable to NATs that have an 'IP address pooling' behavior of 'Paired' [RFC4787].")
_NatAddrMapNotifyThreshold_Type = Unsigned32
_NatAddrMapNotifyThreshold_Object = MibTableColumn
natAddrMapNotifyThreshold = _NatAddrMapNotifyThreshold_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 13, 1, 4),
    _NatAddrMapNotifyThreshold_Type()
)
natAddrMapNotifyThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natAddrMapNotifyThreshold.setStatus("current")
if mibBuilder.loadTexts:
    natAddrMapNotifyThreshold.setDescription("See natNotifAddrMappings.")
_NatLimitFragments_Type = Unsigned32
_NatLimitFragments_Object = MibTableColumn
natLimitFragments = _NatLimitFragments_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 13, 1, 5),
    _NatLimitFragments_Type()
)
natLimitFragments.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natLimitFragments.setStatus("current")
if mibBuilder.loadTexts:
    natLimitFragments.setDescription("Global limit on the total number of fragments pending reassembly. Zero means unlimited. This limit is only applicable to NATs having 'Receive Fragments Out of Order' behavior [RFC4787].")
_NatLimitSubscribers_Type = Unsigned32
_NatLimitSubscribers_Object = MibTableColumn
natLimitSubscribers = _NatLimitSubscribers_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 13, 1, 6),
    _NatLimitSubscribers_Type()
)
natLimitSubscribers.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natLimitSubscribers.setStatus("current")
if mibBuilder.loadTexts:
    natLimitSubscribers.setDescription("Global limit on the number of subscribers with active mappings. Zero means unlimited.")
_NatPoolObjects_ObjectIdentity = ObjectIdentity
natPoolObjects = _NatPoolObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 123, 1, 14)
)
_NatPoolTable_Object = MibTable
natPoolTable = _NatPoolTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 1)
)
if mibBuilder.loadTexts:
    natPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    natPoolTable.setDescription("Table of pools.")
_NatPoolEntry_Object = MibTableRow
natPoolEntry = _NatPoolEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 1, 1)
)
natPoolEntry.setIndexNames(
    (0, "NAT-MIB", "natInstanceIndex"),
    (0, "NAT-MIB", "natPoolIndex"),
)
if mibBuilder.loadTexts:
    natPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    natPoolEntry.setDescription("Entry in the table of pools.")
_NatPoolIndex_Type = NatPoolId
_NatPoolIndex_Object = MibTableColumn
natPoolIndex = _NatPoolIndex_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 1, 1, 1),
    _NatPoolIndex_Type()
)
natPoolIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natPoolIndex.setStatus("current")
if mibBuilder.loadTexts:
    natPoolIndex.setDescription("Index of an address pool.")


class _NatPoolRealm_Type(SnmpAdminString):
    """Custom type natPoolRealm based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_NatPoolRealm_Type.__name__ = "SnmpAdminString"
_NatPoolRealm_Object = MibTableColumn
natPoolRealm = _NatPoolRealm_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 1, 1, 2),
    _NatPoolRealm_Type()
)
natPoolRealm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natPoolRealm.setStatus("current")
if mibBuilder.loadTexts:
    natPoolRealm.setDescription("Realm to which this pool's addresses belong.")


class _NatPoolWatermarkLow_Type(Integer32):
    """Custom type natPoolWatermarkLow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 100),
    )


_NatPoolWatermarkLow_Type.__name__ = "Integer32"
_NatPoolWatermarkLow_Object = MibTableColumn
natPoolWatermarkLow = _NatPoolWatermarkLow_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 1, 1, 3),
    _NatPoolWatermarkLow_Type()
)
natPoolWatermarkLow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natPoolWatermarkLow.setStatus("current")
if mibBuilder.loadTexts:
    natPoolWatermarkLow.setDescription("Low watermark on a pool's usage, in percentage of the total number of ports available. If set to -1, the watermark is disabled. Otherwise when the usage percentage becomes lower than or equal to natPoolWatermarkLow, a notification is sent. The NAT may also start behaving in low usage mode (this is implementation-defined). The pool's current usage percentage can be computed by summing (natPoolRangeAllocations - natPoolRangeDeallocations) over all address ranges belonging to this pool, then dividing by the total number of IP addresses in this pool and by the size of the port range in this pool (natPoolPortMax - natPoolPortMin + 1).")


class _NatPoolWatermarkHigh_Type(Integer32):
    """Custom type natPoolWatermarkHigh based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 100),
    )


_NatPoolWatermarkHigh_Type.__name__ = "Integer32"
_NatPoolWatermarkHigh_Object = MibTableColumn
natPoolWatermarkHigh = _NatPoolWatermarkHigh_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 1, 1, 4),
    _NatPoolWatermarkHigh_Type()
)
natPoolWatermarkHigh.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natPoolWatermarkHigh.setStatus("current")
if mibBuilder.loadTexts:
    natPoolWatermarkHigh.setDescription("High watermark on a pool's usage, in percentage of the total number of ports available. If set to -1, the watermark is disabled. Otherwise, when the usage percentage becomes higher than or equal to natPoolWatermarkHigh, a notification is sent. The NAT may also start behaving in high usage mode (this is implementation-defined).")
_NatPoolPortMin_Type = InetPortNumber
_NatPoolPortMin_Object = MibTableColumn
natPoolPortMin = _NatPoolPortMin_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 1, 1, 5),
    _NatPoolPortMin_Type()
)
natPoolPortMin.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natPoolPortMin.setStatus("current")
if mibBuilder.loadTexts:
    natPoolPortMin.setDescription("Minimal port number to be allocated in this pool.")
_NatPoolPortMax_Type = InetPortNumber
_NatPoolPortMax_Object = MibTableColumn
natPoolPortMax = _NatPoolPortMax_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 1, 1, 6),
    _NatPoolPortMax_Type()
)
natPoolPortMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    natPoolPortMax.setStatus("current")
if mibBuilder.loadTexts:
    natPoolPortMax.setDescription("Maximal port number to be allocated in this pool.")
_NatPoolRangeTable_Object = MibTable
natPoolRangeTable = _NatPoolRangeTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 2)
)
if mibBuilder.loadTexts:
    natPoolRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    natPoolRangeTable.setDescription("This table contains address ranges used by pool entries.")
_NatPoolRangeEntry_Object = MibTableRow
natPoolRangeEntry = _NatPoolRangeEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 2, 1)
)
natPoolRangeEntry.setIndexNames(
    (0, "NAT-MIB", "natInstanceIndex"),
    (0, "NAT-MIB", "natPoolRangePoolIndex"),
)
if mibBuilder.loadTexts:
    natPoolRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    natPoolRangeEntry.setDescription("NAT pool address range.")
_NatPoolRangePoolIndex_Type = NatPoolId
_NatPoolRangePoolIndex_Object = MibTableColumn
natPoolRangePoolIndex = _NatPoolRangePoolIndex_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 2, 1, 1),
    _NatPoolRangePoolIndex_Type()
)
natPoolRangePoolIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natPoolRangePoolIndex.setStatus("current")
if mibBuilder.loadTexts:
    natPoolRangePoolIndex.setDescription("Index of the address pool to which this address range belongs. See natPoolIndex.")
_NatPoolRangeType_Type = InetAddressType
_NatPoolRangeType_Object = MibTableColumn
natPoolRangeType = _NatPoolRangeType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 2, 1, 2),
    _NatPoolRangeType_Type()
)
natPoolRangeType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natPoolRangeType.setStatus("current")
if mibBuilder.loadTexts:
    natPoolRangeType.setDescription("The address type of natPoolRangeBegin and natPoolRangeEnd.")
_NatPoolRangeBegin_Type = InetAddress
_NatPoolRangeBegin_Object = MibTableColumn
natPoolRangeBegin = _NatPoolRangeBegin_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 2, 1, 3),
    _NatPoolRangeBegin_Type()
)
natPoolRangeBegin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natPoolRangeBegin.setStatus("current")
if mibBuilder.loadTexts:
    natPoolRangeBegin.setDescription("Lowest address included in this range.")
_NatPoolRangeEnd_Type = InetAddress
_NatPoolRangeEnd_Object = MibTableColumn
natPoolRangeEnd = _NatPoolRangeEnd_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 2, 1, 4),
    _NatPoolRangeEnd_Type()
)
natPoolRangeEnd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natPoolRangeEnd.setStatus("current")
if mibBuilder.loadTexts:
    natPoolRangeEnd.setDescription("Highest address included in this range.")
_NatPoolRangeAllocations_Type = Counter64
_NatPoolRangeAllocations_Object = MibTableColumn
natPoolRangeAllocations = _NatPoolRangeAllocations_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 2, 1, 5),
    _NatPoolRangeAllocations_Type()
)
natPoolRangeAllocations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natPoolRangeAllocations.setStatus("current")
if mibBuilder.loadTexts:
    natPoolRangeAllocations.setDescription("Number of ports that have been allocated on the addresses in this range.")
_NatPoolRangeDeallocations_Type = Counter64
_NatPoolRangeDeallocations_Object = MibTableColumn
natPoolRangeDeallocations = _NatPoolRangeDeallocations_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 14, 2, 1, 6),
    _NatPoolRangeDeallocations_Type()
)
natPoolRangeDeallocations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natPoolRangeDeallocations.setStatus("current")
if mibBuilder.loadTexts:
    natPoolRangeDeallocations.setDescription("Number of ports that have been allocated and then deallocated on the addresses in this range. The number of ports currently allocated on the addresses in this range can be computed by subtracting natPoolRangeDeallocations from natPoolRangeAllocations.")
_NatMapObjects_ObjectIdentity = ObjectIdentity
natMapObjects = _NatMapObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 123, 1, 15)
)
_NatMapIntAddrTable_Object = MibTable
natMapIntAddrTable = _NatMapIntAddrTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 1)
)
if mibBuilder.loadTexts:
    natMapIntAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    natMapIntAddrTable.setDescription("Table of mappings from internal to external address. This table is only applicable to NATs that have an 'IP address pooling' behavior of 'Paired' [RFC4787].")
_NatMapIntAddrEntry_Object = MibTableRow
natMapIntAddrEntry = _NatMapIntAddrEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 1, 1)
)
natMapIntAddrEntry.setIndexNames(
    (0, "NAT-MIB", "natInstanceIndex"),
    (0, "NAT-MIB", "natMapIntAddrIntRealm"),
    (0, "NAT-MIB", "natMapIntAddrIntType"),
    (0, "NAT-MIB", "natMapIntAddrInt"),
)
if mibBuilder.loadTexts:
    natMapIntAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    natMapIntAddrEntry.setDescription("Mapping from internal to external address.")


class _NatMapIntAddrIntRealm_Type(SnmpAdminString):
    """Custom type natMapIntAddrIntRealm based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_NatMapIntAddrIntRealm_Type.__name__ = "SnmpAdminString"
_NatMapIntAddrIntRealm_Object = MibTableColumn
natMapIntAddrIntRealm = _NatMapIntAddrIntRealm_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 1, 1, 1),
    _NatMapIntAddrIntRealm_Type()
)
natMapIntAddrIntRealm.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natMapIntAddrIntRealm.setStatus("current")
if mibBuilder.loadTexts:
    natMapIntAddrIntRealm.setDescription("Realm to which natMapIntAddrInt belongs.")
_NatMapIntAddrExtRealm_Type = SnmpAdminString
_NatMapIntAddrExtRealm_Object = MibTableColumn
natMapIntAddrExtRealm = _NatMapIntAddrExtRealm_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 1, 1, 2),
    _NatMapIntAddrExtRealm_Type()
)
natMapIntAddrExtRealm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMapIntAddrExtRealm.setStatus("current")
if mibBuilder.loadTexts:
    natMapIntAddrExtRealm.setDescription("Realm to which natMapIntAddrExt belongs.")
_NatMapIntAddrIntType_Type = InetAddressType
_NatMapIntAddrIntType_Object = MibTableColumn
natMapIntAddrIntType = _NatMapIntAddrIntType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 1, 1, 3),
    _NatMapIntAddrIntType_Type()
)
natMapIntAddrIntType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natMapIntAddrIntType.setStatus("current")
if mibBuilder.loadTexts:
    natMapIntAddrIntType.setDescription("Address type for natMapIntAddrInt.")


class _NatMapIntAddrInt_Type(InetAddress):
    """Custom type natMapIntAddrInt based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )


_NatMapIntAddrInt_Type.__name__ = "InetAddress"
_NatMapIntAddrInt_Object = MibTableColumn
natMapIntAddrInt = _NatMapIntAddrInt_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 1, 1, 4),
    _NatMapIntAddrInt_Type()
)
natMapIntAddrInt.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natMapIntAddrInt.setStatus("current")
if mibBuilder.loadTexts:
    natMapIntAddrInt.setDescription("Internal address.")
_NatMapIntAddrExtType_Type = InetAddressType
_NatMapIntAddrExtType_Object = MibTableColumn
natMapIntAddrExtType = _NatMapIntAddrExtType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 1, 1, 5),
    _NatMapIntAddrExtType_Type()
)
natMapIntAddrExtType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMapIntAddrExtType.setStatus("current")
if mibBuilder.loadTexts:
    natMapIntAddrExtType.setDescription("Address type for natMapIntAddrExt.")
_NatMapIntAddrExt_Type = InetAddress
_NatMapIntAddrExt_Object = MibTableColumn
natMapIntAddrExt = _NatMapIntAddrExt_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 1, 1, 6),
    _NatMapIntAddrExt_Type()
)
natMapIntAddrExt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMapIntAddrExt.setStatus("current")
if mibBuilder.loadTexts:
    natMapIntAddrExt.setDescription("External address.")


class _NatMapIntAddrSubsIndex_Type(Unsigned32):
    """Custom type natMapIntAddrSubsIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_NatMapIntAddrSubsIndex_Type.__name__ = "Unsigned32"
_NatMapIntAddrSubsIndex_Object = MibTableColumn
natMapIntAddrSubsIndex = _NatMapIntAddrSubsIndex_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 1, 1, 7),
    _NatMapIntAddrSubsIndex_Type()
)
natMapIntAddrSubsIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMapIntAddrSubsIndex.setStatus("current")
if mibBuilder.loadTexts:
    natMapIntAddrSubsIndex.setDescription("Subscriber to which this address mapping applies, or zero if it applies to all subscribers.")
_NatMappingTable_Object = MibTable
natMappingTable = _NatMappingTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2)
)
if mibBuilder.loadTexts:
    natMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    natMappingTable.setDescription("Table of mappings indexed by external 3-tuple.")
_NatMappingEntry_Object = MibTableRow
natMappingEntry = _NatMappingEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1)
)
natMappingEntry.setIndexNames(
    (0, "NAT-MIB", "natInstanceIndex"),
    (0, "NAT-MIB", "natMappingProto"),
    (0, "NAT-MIB", "natMappingExtRealm"),
    (0, "NAT-MIB", "natMappingExtAddressType"),
    (0, "NAT-MIB", "natMappingExtAddress"),
    (0, "NAT-MIB", "natMappingExtPort"),
)
if mibBuilder.loadTexts:
    natMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    natMappingEntry.setDescription("A single NAT mapping.")
_NatMappingProto_Type = ProtocolNumber
_NatMappingProto_Object = MibTableColumn
natMappingProto = _NatMappingProto_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1, 1),
    _NatMappingProto_Type()
)
natMappingProto.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natMappingProto.setStatus("current")
if mibBuilder.loadTexts:
    natMappingProto.setDescription("The mapping's transport protocol number.")


class _NatMappingExtRealm_Type(SnmpAdminString):
    """Custom type natMappingExtRealm based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_NatMappingExtRealm_Type.__name__ = "SnmpAdminString"
_NatMappingExtRealm_Object = MibTableColumn
natMappingExtRealm = _NatMappingExtRealm_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1, 2),
    _NatMappingExtRealm_Type()
)
natMappingExtRealm.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natMappingExtRealm.setStatus("current")
if mibBuilder.loadTexts:
    natMappingExtRealm.setDescription("The realm to which natMappingExtAddress belongs.")
_NatMappingExtAddressType_Type = InetAddressType
_NatMappingExtAddressType_Object = MibTableColumn
natMappingExtAddressType = _NatMappingExtAddressType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1, 3),
    _NatMappingExtAddressType_Type()
)
natMappingExtAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natMappingExtAddressType.setStatus("current")
if mibBuilder.loadTexts:
    natMappingExtAddressType.setDescription("Type of the mapping's external address.")


class _NatMappingExtAddress_Type(InetAddress):
    """Custom type natMappingExtAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )


_NatMappingExtAddress_Type.__name__ = "InetAddress"
_NatMappingExtAddress_Object = MibTableColumn
natMappingExtAddress = _NatMappingExtAddress_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1, 4),
    _NatMappingExtAddress_Type()
)
natMappingExtAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natMappingExtAddress.setStatus("current")
if mibBuilder.loadTexts:
    natMappingExtAddress.setDescription("The mapping's external address. If this is the undefined address, all external addresses are mapped to the internal address.")
_NatMappingExtPort_Type = InetPortNumber
_NatMappingExtPort_Object = MibTableColumn
natMappingExtPort = _NatMappingExtPort_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1, 5),
    _NatMappingExtPort_Type()
)
natMappingExtPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natMappingExtPort.setStatus("current")
if mibBuilder.loadTexts:
    natMappingExtPort.setDescription("The mapping's external port number. If this is zero, all external ports are mapped to the internal port.")
_NatMappingIntRealm_Type = SnmpAdminString
_NatMappingIntRealm_Object = MibTableColumn
natMappingIntRealm = _NatMappingIntRealm_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1, 6),
    _NatMappingIntRealm_Type()
)
natMappingIntRealm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMappingIntRealm.setStatus("current")
if mibBuilder.loadTexts:
    natMappingIntRealm.setDescription("The realm to which natMappingIntAddress belongs.")
_NatMappingIntAddressType_Type = InetAddressType
_NatMappingIntAddressType_Object = MibTableColumn
natMappingIntAddressType = _NatMappingIntAddressType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1, 7),
    _NatMappingIntAddressType_Type()
)
natMappingIntAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMappingIntAddressType.setStatus("current")
if mibBuilder.loadTexts:
    natMappingIntAddressType.setDescription("Type of the mapping's internal address.")
_NatMappingIntAddress_Type = InetAddress
_NatMappingIntAddress_Object = MibTableColumn
natMappingIntAddress = _NatMappingIntAddress_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1, 8),
    _NatMappingIntAddress_Type()
)
natMappingIntAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMappingIntAddress.setStatus("current")
if mibBuilder.loadTexts:
    natMappingIntAddress.setDescription("The mapping's internal address. If this is the undefined address, addresses are not translated.")
_NatMappingIntPort_Type = InetPortNumber
_NatMappingIntPort_Object = MibTableColumn
natMappingIntPort = _NatMappingIntPort_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1, 9),
    _NatMappingIntPort_Type()
)
natMappingIntPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMappingIntPort.setStatus("current")
if mibBuilder.loadTexts:
    natMappingIntPort.setDescription("The mapping's internal port number. If this is zero, ports are not translated.")


class _NatMappingPool_Type(Unsigned32):
    """Custom type natMappingPool based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_NatMappingPool_Type.__name__ = "Unsigned32"
_NatMappingPool_Object = MibTableColumn
natMappingPool = _NatMappingPool_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1, 10),
    _NatMappingPool_Type()
)
natMappingPool.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMappingPool.setStatus("current")
if mibBuilder.loadTexts:
    natMappingPool.setDescription("Index of the pool that contains this mapping's external address and port. If zero, no pool is associated with this mapping.")
_NatMappingMapBehavior_Type = NatBehaviorType
_NatMappingMapBehavior_Object = MibTableColumn
natMappingMapBehavior = _NatMappingMapBehavior_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1, 11),
    _NatMappingMapBehavior_Type()
)
natMappingMapBehavior.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMappingMapBehavior.setStatus("current")
if mibBuilder.loadTexts:
    natMappingMapBehavior.setDescription("Mapping behavior as described in [RFC4787] section 4.1.")
_NatMappingFilterBehavior_Type = NatBehaviorType
_NatMappingFilterBehavior_Object = MibTableColumn
natMappingFilterBehavior = _NatMappingFilterBehavior_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1, 12),
    _NatMappingFilterBehavior_Type()
)
natMappingFilterBehavior.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMappingFilterBehavior.setStatus("current")
if mibBuilder.loadTexts:
    natMappingFilterBehavior.setDescription("Filtering behavior as described in [RFC4787] section 5.")
_NatMappingAddressPooling_Type = NatPoolingType
_NatMappingAddressPooling_Object = MibTableColumn
natMappingAddressPooling = _NatMappingAddressPooling_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1, 13),
    _NatMappingAddressPooling_Type()
)
natMappingAddressPooling.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMappingAddressPooling.setStatus("current")
if mibBuilder.loadTexts:
    natMappingAddressPooling.setDescription("Type of address pooling behavior that was used to create this mapping.")
_NatMappingSubsIndex_Type = SubscriberIndex
_NatMappingSubsIndex_Object = MibTableColumn
natMappingSubsIndex = _NatMappingSubsIndex_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 15, 2, 1, 14),
    _NatMappingSubsIndex_Type()
)
natMappingSubsIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natMappingSubsIndex.setStatus("current")
if mibBuilder.loadTexts:
    natMappingSubsIndex.setDescription("Subscriber using this mapping.")
_NatSubscribers_ObjectIdentity = ObjectIdentity
natSubscribers = _NatSubscribers_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 123, 1, 16)
)
_NatSubscribersTable_Object = MibTable
natSubscribersTable = _NatSubscribersTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1)
)
if mibBuilder.loadTexts:
    natSubscribersTable.setStatus("current")
if mibBuilder.loadTexts:
    natSubscribersTable.setDescription("Table of CGN subscribers.")
_NatSubscribersEntry_Object = MibTableRow
natSubscribersEntry = _NatSubscribersEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1)
)
natSubscribersEntry.setIndexNames(
    (0, "NAT-MIB", "natInstanceIndex"),
    (0, "NAT-MIB", "natSubscriberIndex"),
)
if mibBuilder.loadTexts:
    natSubscribersEntry.setStatus("current")
if mibBuilder.loadTexts:
    natSubscribersEntry.setDescription("Each entry describes a single CGN subscriber or a host served by a managed enterprise NAT.")
_NatSubscriberIndex_Type = SubscriberIndex
_NatSubscriberIndex_Object = MibTableColumn
natSubscriberIndex = _NatSubscriberIndex_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 1),
    _NatSubscriberIndex_Type()
)
natSubscriberIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natSubscriberIndex.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberIndex.setDescription("Index of the subscriber or host.")
_NatSubscriberIdentifierType_Type = SubscriberIdentifierType
_NatSubscriberIdentifierType_Object = MibTableColumn
natSubscriberIdentifierType = _NatSubscriberIdentifierType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 2),
    _NatSubscriberIdentifierType_Type()
)
natSubscriberIdentifierType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberIdentifierType.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberIdentifierType.setDescription("Type of additional information needed to identify the subscriber or host from incoming packets, when the packet source address does not do so unambiguously. The implementation MUST ensure that the type and the identifier value provided are synchronized, as follows. Unused identifier values MUST be zero or equivalent. Type Identifier object null(0) None. interfaces(1) natSubsInterfaceIdentifierTable vlan(2) natSubscriberVlanIdentifier vpn(3) natSubscriberVpnIdentifier ipencaps(4) natSubscriberIPEncapsIdType and natSubscriberIPEncapsIdAddr other(5) As specified by the implementation")
_NatSubscriberIntPrefixType_Type = InetAddressType
_NatSubscriberIntPrefixType_Object = MibTableColumn
natSubscriberIntPrefixType = _NatSubscriberIntPrefixType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 3),
    _NatSubscriberIntPrefixType_Type()
)
natSubscriberIntPrefixType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberIntPrefixType.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberIntPrefixType.setDescription("Subscriber's internal prefix type.")
_NatSubscriberIntPrefix_Type = InetAddress
_NatSubscriberIntPrefix_Object = MibTableColumn
natSubscriberIntPrefix = _NatSubscriberIntPrefix_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 4),
    _NatSubscriberIntPrefix_Type()
)
natSubscriberIntPrefix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberIntPrefix.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberIntPrefix.setDescription("Prefix assigned to a subscriber's CPE.")
_NatSubscriberIntPrefixLength_Type = InetAddressPrefixLength
_NatSubscriberIntPrefixLength_Object = MibTableColumn
natSubscriberIntPrefixLength = _NatSubscriberIntPrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 5),
    _NatSubscriberIntPrefixLength_Type()
)
natSubscriberIntPrefixLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberIntPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberIntPrefixLength.setDescription("Length of the prefix assigned to a subscriber's CPE, in bits. In case a single address is assigned, this will be 32 for IPv4 and 128 for IPv6.")
_NatSubscriberRealm_Type = SnmpAdminString
_NatSubscriberRealm_Object = MibTableColumn
natSubscriberRealm = _NatSubscriberRealm_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 6),
    _NatSubscriberRealm_Type()
)
natSubscriberRealm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberRealm.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberRealm.setDescription("The realm to which this subscriber belongs.")
_NatSubscriberTranslations_Type = Counter64
_NatSubscriberTranslations_Object = MibTableColumn
natSubscriberTranslations = _NatSubscriberTranslations_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 7),
    _NatSubscriberTranslations_Type()
)
natSubscriberTranslations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberTranslations.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberTranslations.setDescription("The number of translated packets received from or sent to this subscriber.")
_NatSubscriberOutOfPortErrors_Type = Counter64
_NatSubscriberOutOfPortErrors_Object = MibTableColumn
natSubscriberOutOfPortErrors = _NatSubscriberOutOfPortErrors_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 8),
    _NatSubscriberOutOfPortErrors_Type()
)
natSubscriberOutOfPortErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberOutOfPortErrors.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberOutOfPortErrors.setDescription("The number of packets received from this subscriber not translated because no external port was available, excluding quota limitations.")
_NatSubscriberResourceErrors_Type = Counter64
_NatSubscriberResourceErrors_Object = MibTableColumn
natSubscriberResourceErrors = _NatSubscriberResourceErrors_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 9),
    _NatSubscriberResourceErrors_Type()
)
natSubscriberResourceErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberResourceErrors.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberResourceErrors.setDescription("The number of packets received from this subscriber not translated because of resource constraints (excluding out-of-port errors and quota drops).")
_NatSubscriberQuotaDrops_Type = Counter64
_NatSubscriberQuotaDrops_Object = MibTableColumn
natSubscriberQuotaDrops = _NatSubscriberQuotaDrops_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 10),
    _NatSubscriberQuotaDrops_Type()
)
natSubscriberQuotaDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberQuotaDrops.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberQuotaDrops.setDescription("The number of incoming packets received from or destined to this subscriber not translated because of quota limitations. Quotas include absolute limits as well as limits on the rate of allocation.")
_NatSubscriberMappingCreations_Type = Counter64
_NatSubscriberMappingCreations_Object = MibTableColumn
natSubscriberMappingCreations = _NatSubscriberMappingCreations_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 11),
    _NatSubscriberMappingCreations_Type()
)
natSubscriberMappingCreations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberMappingCreations.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberMappingCreations.setDescription("Number of mappings created by or for this subscriber.")
_NatSubscriberMappingRemovals_Type = Counter64
_NatSubscriberMappingRemovals_Object = MibTableColumn
natSubscriberMappingRemovals = _NatSubscriberMappingRemovals_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 12),
    _NatSubscriberMappingRemovals_Type()
)
natSubscriberMappingRemovals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberMappingRemovals.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberMappingRemovals.setDescription("Number of mappings removed by or for this subscriber.")
_NatSubscriberLimitMappings_Type = Unsigned32
_NatSubscriberLimitMappings_Object = MibTableColumn
natSubscriberLimitMappings = _NatSubscriberLimitMappings_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 13),
    _NatSubscriberLimitMappings_Type()
)
natSubscriberLimitMappings.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natSubscriberLimitMappings.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberLimitMappings.setDescription("Limit on the number of active mappings created by or for this subscriber. Zero means unlimited.")
_NatSubscriberMapNotifyThresh_Type = Unsigned32
_NatSubscriberMapNotifyThresh_Object = MibTableColumn
natSubscriberMapNotifyThresh = _NatSubscriberMapNotifyThresh_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 14),
    _NatSubscriberMapNotifyThresh_Type()
)
natSubscriberMapNotifyThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    natSubscriberMapNotifyThresh.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberMapNotifyThresh.setDescription("See natNotifSubscriberMappings.")
_NatSubscriberVlanIdentifier_Type = VlanIndexOrZero
_NatSubscriberVlanIdentifier_Object = MibTableColumn
natSubscriberVlanIdentifier = _NatSubscriberVlanIdentifier_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 15),
    _NatSubscriberVlanIdentifier_Type()
)
natSubscriberVlanIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberVlanIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberVlanIdentifier.setDescription("When non-zero, VLAN index used to identify subscriber in combination with packet source address.")
_NatSubscriberVpnIdentifier_Type = VPNIdOrZero
_NatSubscriberVpnIdentifier_Object = MibTableColumn
natSubscriberVpnIdentifier = _NatSubscriberVpnIdentifier_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 16),
    _NatSubscriberVpnIdentifier_Type()
)
natSubscriberVpnIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberVpnIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberVpnIdentifier.setDescription("When non-zero, VPN identifier used to identify subscriber in combination with packet source address.")
_NatSubscriberIPEncapsIdType_Type = InetAddressType
_NatSubscriberIPEncapsIdType_Object = MibTableColumn
natSubscriberIPEncapsIdType = _NatSubscriberIPEncapsIdType_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 17),
    _NatSubscriberIPEncapsIdType_Type()
)
natSubscriberIPEncapsIdType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberIPEncapsIdType.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberIPEncapsIdType.setDescription("When not unknown(0), type of address of encapsulating IP ingress tunnel.")
_NatSubscriberIPEncapsIdAddr_Type = InetAddress
_NatSubscriberIPEncapsIdAddr_Object = MibTableColumn
natSubscriberIPEncapsIdAddr = _NatSubscriberIPEncapsIdAddr_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 1, 1, 18),
    _NatSubscriberIPEncapsIdAddr_Type()
)
natSubscriberIPEncapsIdAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubscriberIPEncapsIdAddr.setStatus("current")
if mibBuilder.loadTexts:
    natSubscriberIPEncapsIdAddr.setDescription("Source address in outer header of packets incoming via IP tunnel, used to identify subscriber in combination with inner packet source address.")
_NatSubsInterfaceIdentifierTable_Object = MibTable
natSubsInterfaceIdentifierTable = _NatSubsInterfaceIdentifierTable_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 2)
)
if mibBuilder.loadTexts:
    natSubsInterfaceIdentifierTable.setStatus("current")
if mibBuilder.loadTexts:
    natSubsInterfaceIdentifierTable.setDescription("Table of interface indexes. If non-empty, used along with packet source address to identify the subscriber sending the packet. 'OR' semantics if multiple interface indexes are present.")
_NatSubsInterfaceIdentifierEntry_Object = MibTableRow
natSubsInterfaceIdentifierEntry = _NatSubsInterfaceIdentifierEntry_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 2, 1)
)
natSubsInterfaceIdentifierEntry.setIndexNames(
    (0, "NAT-MIB", "natInstanceIndex"),
    (0, "NAT-MIB", "natSubsInterfaceIdSubsIndex"),
    (0, "NAT-MIB", "natSubsInterfaceIdRowIndex"),
)
if mibBuilder.loadTexts:
    natSubsInterfaceIdentifierEntry.setStatus("current")
if mibBuilder.loadTexts:
    natSubsInterfaceIdentifierEntry.setDescription("Each entry provides a single interface index.")
_NatSubsInterfaceIdSubsIndex_Type = SubscriberIndex
_NatSubsInterfaceIdSubsIndex_Object = MibTableColumn
natSubsInterfaceIdSubsIndex = _NatSubsInterfaceIdSubsIndex_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 2, 1, 1),
    _NatSubsInterfaceIdSubsIndex_Type()
)
natSubsInterfaceIdSubsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natSubsInterfaceIdSubsIndex.setStatus("current")
if mibBuilder.loadTexts:
    natSubsInterfaceIdSubsIndex.setDescription("Index of the subscriber to which this conceptual table is related.")
_NatSubsInterfaceIdRowIndex_Type = SubsInterfaceIdRowIndex
_NatSubsInterfaceIdRowIndex_Object = MibTableColumn
natSubsInterfaceIdRowIndex = _NatSubsInterfaceIdRowIndex_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 2, 1, 2),
    _NatSubsInterfaceIdRowIndex_Type()
)
natSubsInterfaceIdRowIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    natSubsInterfaceIdRowIndex.setStatus("current")
if mibBuilder.loadTexts:
    natSubsInterfaceIdRowIndex.setDescription("Row index.")
_NatSubsInterfaceIndex_Type = InterfaceIndex
_NatSubsInterfaceIndex_Object = MibTableColumn
natSubsInterfaceIndex = _NatSubsInterfaceIndex_Object(
    (1, 3, 6, 1, 2, 1, 123, 1, 16, 2, 1, 3),
    _NatSubsInterfaceIndex_Type()
)
natSubsInterfaceIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    natSubsInterfaceIndex.setStatus("current")
if mibBuilder.loadTexts:
    natSubsInterfaceIndex.setDescription("Interface index of an ingress interface through which packets from this subscriber may flow.")
_NatMIBConformance_ObjectIdentity = ObjectIdentity
natMIBConformance = _NatMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 123, 2)
)
_NatMIBGroups_ObjectIdentity = ObjectIdentity
natMIBGroups = _NatMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 123, 2, 1)
)
_NatMIBCompliances_ObjectIdentity = ObjectIdentity
natMIBCompliances = _NatMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 123, 2, 2)
)

# Managed Objects groups

natConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 123, 2, 1, 1)
)
natConfigGroup.setObjects(
      *(("NAT-MIB", "natInterfaceRealm"),
        ("NAT-MIB", "natInterfaceServiceType"),
        ("NAT-MIB", "natInterfaceStorageType"),
        ("NAT-MIB", "natInterfaceRowStatus"),
        ("NAT-MIB", "natAddrMapName"),
        ("NAT-MIB", "natAddrMapEntryType"),
        ("NAT-MIB", "natAddrMapTranslationEntity"),
        ("NAT-MIB", "natAddrMapLocalAddrType"),
        ("NAT-MIB", "natAddrMapLocalAddrFrom"),
        ("NAT-MIB", "natAddrMapLocalAddrTo"),
        ("NAT-MIB", "natAddrMapLocalPortFrom"),
        ("NAT-MIB", "natAddrMapLocalPortTo"),
        ("NAT-MIB", "natAddrMapGlobalAddrType"),
        ("NAT-MIB", "natAddrMapGlobalAddrFrom"),
        ("NAT-MIB", "natAddrMapGlobalAddrTo"),
        ("NAT-MIB", "natAddrMapGlobalPortFrom"),
        ("NAT-MIB", "natAddrMapGlobalPortTo"),
        ("NAT-MIB", "natAddrMapProtocol"),
        ("NAT-MIB", "natAddrMapStorageType"),
        ("NAT-MIB", "natAddrMapRowStatus"),
        ("NAT-MIB", "natBindDefIdleTimeout"),
        ("NAT-MIB", "natUdpDefIdleTimeout"),
        ("NAT-MIB", "natIcmpDefIdleTimeout"),
        ("NAT-MIB", "natOtherDefIdleTimeout"),
        ("NAT-MIB", "natTcpDefIdleTimeout"),
        ("NAT-MIB", "natTcpDefNegTimeout"),
        ("NAT-MIB", "natNotifThrottlingInterval"))
)
if mibBuilder.loadTexts:
    natConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    natConfigGroup.setDescription("A collection of configuration-related information required to support management of devices supporting NAT.")

natTranslationGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 123, 2, 1, 2)
)
natTranslationGroup.setObjects(
      *(("NAT-MIB", "natAddrBindNumberOfEntries"),
        ("NAT-MIB", "natAddrBindGlobalAddrType"),
        ("NAT-MIB", "natAddrBindGlobalAddr"),
        ("NAT-MIB", "natAddrBindId"),
        ("NAT-MIB", "natAddrBindTranslationEntity"),
        ("NAT-MIB", "natAddrBindType"),
        ("NAT-MIB", "natAddrBindMapIndex"),
        ("NAT-MIB", "natAddrBindSessions"),
        ("NAT-MIB", "natAddrBindMaxIdleTime"),
        ("NAT-MIB", "natAddrBindCurrentIdleTime"),
        ("NAT-MIB", "natAddrBindInTranslates"),
        ("NAT-MIB", "natAddrBindOutTranslates"),
        ("NAT-MIB", "natAddrPortBindNumberOfEntries"),
        ("NAT-MIB", "natAddrPortBindGlobalAddrType"),
        ("NAT-MIB", "natAddrPortBindGlobalAddr"),
        ("NAT-MIB", "natAddrPortBindGlobalPort"),
        ("NAT-MIB", "natAddrPortBindId"),
        ("NAT-MIB", "natAddrPortBindTranslationEntity"),
        ("NAT-MIB", "natAddrPortBindType"),
        ("NAT-MIB", "natAddrPortBindMapIndex"),
        ("NAT-MIB", "natAddrPortBindSessions"),
        ("NAT-MIB", "natAddrPortBindMaxIdleTime"),
        ("NAT-MIB", "natAddrPortBindCurrentIdleTime"),
        ("NAT-MIB", "natAddrPortBindInTranslates"),
        ("NAT-MIB", "natAddrPortBindOutTranslates"),
        ("NAT-MIB", "natSessionPrivateSrcEPBindId"),
        ("NAT-MIB", "natSessionPrivateSrcEPBindMode"),
        ("NAT-MIB", "natSessionPrivateDstEPBindId"),
        ("NAT-MIB", "natSessionPrivateDstEPBindMode"),
        ("NAT-MIB", "natSessionDirection"),
        ("NAT-MIB", "natSessionUpTime"),
        ("NAT-MIB", "natSessionAddrMapIndex"),
        ("NAT-MIB", "natSessionProtocolType"),
        ("NAT-MIB", "natSessionPrivateAddrType"),
        ("NAT-MIB", "natSessionPrivateSrcAddr"),
        ("NAT-MIB", "natSessionPrivateSrcPort"),
        ("NAT-MIB", "natSessionPrivateDstAddr"),
        ("NAT-MIB", "natSessionPrivateDstPort"),
        ("NAT-MIB", "natSessionPublicAddrType"),
        ("NAT-MIB", "natSessionPublicSrcAddr"),
        ("NAT-MIB", "natSessionPublicSrcPort"),
        ("NAT-MIB", "natSessionPublicDstAddr"),
        ("NAT-MIB", "natSessionPublicDstPort"),
        ("NAT-MIB", "natSessionMaxIdleTime"),
        ("NAT-MIB", "natSessionCurrentIdleTime"),
        ("NAT-MIB", "natSessionInTranslates"),
        ("NAT-MIB", "natSessionOutTranslates"))
)
if mibBuilder.loadTexts:
    natTranslationGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    natTranslationGroup.setDescription("A collection of BIND-related objects required to support management of devices supporting NAT.")

natStatsInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 123, 2, 1, 3)
)
natStatsInterfaceGroup.setObjects(
      *(("NAT-MIB", "natInterfaceInTranslates"),
        ("NAT-MIB", "natInterfaceOutTranslates"),
        ("NAT-MIB", "natInterfaceDiscards"))
)
if mibBuilder.loadTexts:
    natStatsInterfaceGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    natStatsInterfaceGroup.setDescription("A collection of NAT statistics associated with the interface on which NAT is configured, to aid troubleshooting/monitoring of the NAT operation.")

natStatsProtocolGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 123, 2, 1, 4)
)
natStatsProtocolGroup.setObjects(
      *(("NAT-MIB", "natProtocolInTranslates"),
        ("NAT-MIB", "natProtocolOutTranslates"),
        ("NAT-MIB", "natProtocolDiscards"))
)
if mibBuilder.loadTexts:
    natStatsProtocolGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    natStatsProtocolGroup.setDescription("A collection of protocol specific NAT statistics, to aid troubleshooting/monitoring of NAT operation.")

natStatsAddrMapGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 123, 2, 1, 5)
)
natStatsAddrMapGroup.setObjects(
      *(("NAT-MIB", "natAddrMapInTranslates"),
        ("NAT-MIB", "natAddrMapOutTranslates"),
        ("NAT-MIB", "natAddrMapDiscards"),
        ("NAT-MIB", "natAddrMapAddrUsed"))
)
if mibBuilder.loadTexts:
    natStatsAddrMapGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    natStatsAddrMapGroup.setDescription("A collection of address map specific NAT statistics, to aid troubleshooting/monitoring of NAT operation.")

natGroupStatelessObjects = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 123, 2, 1, 7)
)
natGroupStatelessObjects.setObjects(
      *(("NAT-MIB", "natInstanceAlias"),
        ("NAT-MIB", "natTranslations"),
        ("NAT-MIB", "natResourceErrors"),
        ("NAT-MIB", "natQuotaDrops"),
        ("NAT-MIB", "natMappingCreations"),
        ("NAT-MIB", "natMappingRemovals"),
        ("NAT-MIB", "natL4ProtocolTranslations"),
        ("NAT-MIB", "natL4ProtocolResourceErrors"),
        ("NAT-MIB", "natL4ProtocolQuotaDrops"),
        ("NAT-MIB", "natL4ProtocolMappingCreations"),
        ("NAT-MIB", "natL4ProtocolMappingRemovals"),
        ("NAT-MIB", "natMappingIntRealm"),
        ("NAT-MIB", "natMappingIntAddressType"),
        ("NAT-MIB", "natMappingIntAddress"),
        ("NAT-MIB", "natMappingIntPort"),
        ("NAT-MIB", "natMappingPool"),
        ("NAT-MIB", "natMappingMapBehavior"),
        ("NAT-MIB", "natMappingFilterBehavior"))
)
if mibBuilder.loadTexts:
    natGroupStatelessObjects.setStatus("current")
if mibBuilder.loadTexts:
    natGroupStatelessObjects.setDescription("Basic counters, limits, and thresholds that do not require stateful NAT. That is, they apply to both stateless and stateful NATs. For this MIB's purposes, stateless NATs are defined as NATs that do not create mappings dynamically (either implicitly or explicitly using, for instance, the Port Control Protocol). Their mappings are created statically by the NAT administrator.")

natGroupStatefulObjects = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 123, 2, 1, 8)
)
natGroupStatefulObjects.setObjects(
      *(("NAT-MIB", "natOutOfPortErrors"),
        ("NAT-MIB", "natL4ProtocolOutOfPortErrors"),
        ("NAT-MIB", "natLimitMappings"),
        ("NAT-MIB", "natMappingsNotifyThreshold"),
        ("NAT-MIB", "natPoolRealm"),
        ("NAT-MIB", "natPoolWatermarkLow"),
        ("NAT-MIB", "natPoolWatermarkHigh"),
        ("NAT-MIB", "natPoolPortMin"),
        ("NAT-MIB", "natPoolPortMax"),
        ("NAT-MIB", "natPoolRangeType"),
        ("NAT-MIB", "natPoolRangeBegin"),
        ("NAT-MIB", "natPoolRangeEnd"),
        ("NAT-MIB", "natPoolRangeAllocations"),
        ("NAT-MIB", "natPoolRangeDeallocations"),
        ("NAT-MIB", "natMappingAddressPooling"))
)
if mibBuilder.loadTexts:
    natGroupStatefulObjects.setStatus("current")
if mibBuilder.loadTexts:
    natGroupStatefulObjects.setDescription("Basic counters, limits, and thresholds that require stateful NAT.")

natGroupAddrMapObjects = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 123, 2, 1, 9)
)
natGroupAddrMapObjects.setObjects(
      *(("NAT-MIB", "natAddressMappingCreations"),
        ("NAT-MIB", "natAddressMappingRemovals"),
        ("NAT-MIB", "natLimitAddressMappings"),
        ("NAT-MIB", "natAddrMapNotifyThreshold"),
        ("NAT-MIB", "natMapIntAddrExtRealm"),
        ("NAT-MIB", "natMapIntAddrExtType"),
        ("NAT-MIB", "natMapIntAddrExt"))
)
if mibBuilder.loadTexts:
    natGroupAddrMapObjects.setStatus("current")
if mibBuilder.loadTexts:
    natGroupAddrMapObjects.setDescription("Objects that require 'Paired IP address pooling' behavior [RFC4787].")

natGroupFragmentObjects = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 123, 2, 1, 10)
)
natGroupFragmentObjects.setObjects(
    ("NAT-MIB", "natLimitFragments")
)
if mibBuilder.loadTexts:
    natGroupFragmentObjects.setStatus("current")
if mibBuilder.loadTexts:
    natGroupFragmentObjects.setDescription("Objects that require 'Receive Fragments Out of Order' behavior [RFC4787].")

natGroupSubscriberObjects = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 123, 2, 1, 13)
)
natGroupSubscriberObjects.setObjects(
      *(("NAT-MIB", "natMapIntAddrSubsIndex"),
        ("NAT-MIB", "natMappingSubsIndex"),
        ("NAT-MIB", "natSubscriberIdentifierType"),
        ("NAT-MIB", "natSubscriberIntPrefixType"),
        ("NAT-MIB", "natSubscriberIntPrefix"),
        ("NAT-MIB", "natSubscriberIntPrefixLength"),
        ("NAT-MIB", "natSubscriberRealm"),
        ("NAT-MIB", "natSubscriberTranslations"),
        ("NAT-MIB", "natSubscriberOutOfPortErrors"),
        ("NAT-MIB", "natSubscriberResourceErrors"),
        ("NAT-MIB", "natSubscriberQuotaDrops"),
        ("NAT-MIB", "natSubscriberMappingCreations"),
        ("NAT-MIB", "natSubscriberMappingRemovals"),
        ("NAT-MIB", "natSubscriberLimitMappings"),
        ("NAT-MIB", "natSubscriberVlanIdentifier"),
        ("NAT-MIB", "natSubscriberVpnIdentifier"),
        ("NAT-MIB", "natSubscriberIPEncapsIdType"),
        ("NAT-MIB", "natSubscriberIPEncapsIdAddr"),
        ("NAT-MIB", "natSubsInterfaceIndex"),
        ("NAT-MIB", "natLimitSubscribers"),
        ("NAT-MIB", "natSubscriberMapNotifyThresh"))
)
if mibBuilder.loadTexts:
    natGroupSubscriberObjects.setStatus("current")
if mibBuilder.loadTexts:
    natGroupSubscriberObjects.setDescription("Per-subscriber counters, limits, and thresholds.")


# Notification objects

natPacketDiscard = NotificationType(
    (1, 3, 6, 1, 2, 1, 123, 0, 1)
)
natPacketDiscard.setObjects(
    ("IF-MIB", "ifIndex")
)
if mibBuilder.loadTexts:
    natPacketDiscard.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    natPacketDiscard.setDescription("This notification is generated when IP packets are discarded by the NAT function; e.g., due to lack of mapping space when NAT is out of addresses or ports. Note that the generation of natPacketDiscard notifications is throttled by the agent, as specified by the 'natNotifThrottlingInterval' object.")

natNotifPoolWatermarkLow = NotificationType(
    (1, 3, 6, 1, 2, 1, 123, 0, 2)
)
natNotifPoolWatermarkLow.setObjects(
    ("NAT-MIB", "natPoolWatermarkLow")
)
if mibBuilder.loadTexts:
    natNotifPoolWatermarkLow.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    natNotifPoolWatermarkLow.setDescription("This notification is generated when a pool's usage percentage becomes lower than or equal to the specified threshold. The threshold is specified by the natPoolWatermarkLow object")

natNotifPoolWatermarkHigh = NotificationType(
    (1, 3, 6, 1, 2, 1, 123, 0, 3)
)
natNotifPoolWatermarkHigh.setObjects(
    ("NAT-MIB", "natPoolWatermarkHigh")
)
if mibBuilder.loadTexts:
    natNotifPoolWatermarkHigh.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    natNotifPoolWatermarkHigh.setDescription("This notification is generated when a pool's usage percentage becomes greater than or equal to the specified threshold. The threshold is specified by the natPoolWatermarkHigh object")

natNotifMappings = NotificationType(
    (1, 3, 6, 1, 2, 1, 123, 0, 4)
)
natNotifMappings.setObjects(
      *(("NAT-MIB", "natMappingCreations"),
        ("NAT-MIB", "natMappingRemovals"))
)
if mibBuilder.loadTexts:
    natNotifMappings.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    natNotifMappings.setDescription("This notification is generated when the number of active mappings exceeds the value of natMappingsNotifyThreshold.")

natNotifAddrMappings = NotificationType(
    (1, 3, 6, 1, 2, 1, 123, 0, 5)
)
natNotifAddrMappings.setObjects(
      *(("NAT-MIB", "natAddressMappingCreations"),
        ("NAT-MIB", "natAddressMappingRemovals"))
)
if mibBuilder.loadTexts:
    natNotifAddrMappings.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    natNotifAddrMappings.setDescription("This notification is generated when the number of active address mappings exceeds the value of natAddrMapNotifyThreshold.")

natNotifSubscriberMappings = NotificationType(
    (1, 3, 6, 1, 2, 1, 123, 0, 6)
)
natNotifSubscriberMappings.setObjects(
      *(("NAT-MIB", "natSubscriberMappingCreations"),
        ("NAT-MIB", "natSubscriberMappingRemovals"))
)
if mibBuilder.loadTexts:
    natNotifSubscriberMappings.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    natNotifSubscriberMappings.setDescription("This notification is generated when the number of active mappings exceeds the value of natSubscriberMapNotifyThresh, unless natSubscriberMapNotifyThresh is zero..")


# Notifications groups

natMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 123, 2, 1, 6)
)
natMIBNotificationGroup.setObjects(
    ("NAT-MIB", "natPacketDiscard")
)
if mibBuilder.loadTexts:
    natMIBNotificationGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    natMIBNotificationGroup.setDescription("A collection of notifications generated by devices supporting this MIB.")

natGroupBasicNotifications = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 123, 2, 1, 11)
)
natGroupBasicNotifications.setObjects(
      *(("NAT-MIB", "natNotifPoolWatermarkLow"),
        ("NAT-MIB", "natNotifPoolWatermarkHigh"),
        ("NAT-MIB", "natNotifMappings"))
)
if mibBuilder.loadTexts:
    natGroupBasicNotifications.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    natGroupBasicNotifications.setDescription("Basic notifications.")

natGroupAddrMapNotifications = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 123, 2, 1, 12)
)
natGroupAddrMapNotifications.setObjects(
    ("NAT-MIB", "natNotifAddrMappings")
)
if mibBuilder.loadTexts:
    natGroupAddrMapNotifications.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    natGroupAddrMapNotifications.setDescription("Notifications about address mappings.")

natGroupSubscriberNotifications = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 123, 2, 1, 14)
)
natGroupSubscriberNotifications.setObjects(
    ("NAT-MIB", "natNotifSubscriberMappings")
)
if mibBuilder.loadTexts:
    natGroupSubscriberNotifications.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    natGroupSubscriberNotifications.setDescription("Subscriber notifications.")


# Agent capabilities


# Module compliance

natMIBFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 123, 2, 2, 1)
)
natMIBFullCompliance.setObjects(
      *(("IF-MIB", "ifCounterDiscontinuityGroup"),
        ("NAT-MIB", "natConfigGroup"),
        ("NAT-MIB", "natTranslationGroup"),
        ("NAT-MIB", "natStatsInterfaceGroup"),
        ("NAT-MIB", "natStatsProtocolGroup"),
        ("NAT-MIB", "natStatsAddrMapGroup"),
        ("NAT-MIB", "natMIBNotificationGroup"))
)
if mibBuilder.loadTexts:
    natMIBFullCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    natMIBFullCompliance.setDescription("When this MIB is implemented with support for read-create, then such an implementation can claim full compliance. Such devices can then be both monitored and configured with this MIB. The following index objects cannot be added as OBJECT clauses but nevertheless have the compliance requirements: ")

natMIBReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 123, 2, 2, 2)
)
natMIBReadOnlyCompliance.setObjects(
      *(("IF-MIB", "ifCounterDiscontinuityGroup"),
        ("NAT-MIB", "natConfigGroup"),
        ("NAT-MIB", "natTranslationGroup"),
        ("NAT-MIB", "natStatsInterfaceGroup"),
        ("NAT-MIB", "natStatsProtocolGroup"),
        ("NAT-MIB", "natStatsAddrMapGroup"),
        ("NAT-MIB", "natMIBNotificationGroup"))
)
if mibBuilder.loadTexts:
    natMIBReadOnlyCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    natMIBReadOnlyCompliance.setDescription("When this MIB is implemented without support for read-create (i.e., in read-only mode), then such an implementation can claim read-only compliance. Such a device can then be monitored but cannot be configured with this MIB. The following index objects cannot be added as OBJECT clauses but nevertheless have the compliance requirements: ")

natBasicStatelessCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 123, 2, 2, 3)
)
natBasicStatelessCompliance.setObjects(
    ("NAT-MIB", "natGroupStatelessObjects")
)
if mibBuilder.loadTexts:
    natBasicStatelessCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    natBasicStatelessCompliance.setDescription("Basic stateless compliance with this MIB is attained when the objects contained in the mandatory groups are implemented.")

natBasicStatefulCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 123, 2, 2, 4)
)
natBasicStatefulCompliance.setObjects(
      *(("NAT-MIB", "natGroupStatelessObjects"),
        ("NAT-MIB", "natGroupStatefulObjects"),
        ("NAT-MIB", "natGroupBasicNotifications"))
)
if mibBuilder.loadTexts:
    natBasicStatefulCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    natBasicStatefulCompliance.setDescription("Basic stateful compliance with this MIB is attained when the objects contained in the mandatory groups are implemented.")

natAddrMapCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 123, 2, 2, 5)
)
natAddrMapCompliance.setObjects(
      *(("NAT-MIB", "natGroupStatelessObjects"),
        ("NAT-MIB", "natGroupStatefulObjects"),
        ("NAT-MIB", "natGroupBasicNotifications"),
        ("NAT-MIB", "natGroupAddrMapObjects"),
        ("NAT-MIB", "natGroupAddrMapNotifications"))
)
if mibBuilder.loadTexts:
    natAddrMapCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    natAddrMapCompliance.setDescription("NATs that have 'Paired IP address pooling' behavior [RFC4787] and implement the objects in this group can claim this level of compliance.")

natFragmentsCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 123, 2, 2, 6)
)
natFragmentsCompliance.setObjects(
      *(("NAT-MIB", "natGroupStatelessObjects"),
        ("NAT-MIB", "natGroupStatefulObjects"),
        ("NAT-MIB", "natGroupBasicNotifications"),
        ("NAT-MIB", "natGroupFragmentObjects"))
)
if mibBuilder.loadTexts:
    natFragmentsCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    natFragmentsCompliance.setDescription("NATs that have 'Receive Fragments Out of Order' behavior [RFC4787] and implement the objects in this group can claim this level of compliance.")

natCGNCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 123, 2, 2, 7)
)
natCGNCompliance.setObjects(
      *(("NAT-MIB", "natGroupStatelessObjects"),
        ("NAT-MIB", "natGroupStatefulObjects"),
        ("NAT-MIB", "natGroupBasicNotifications"),
        ("NAT-MIB", "natGroupAddrMapObjects"),
        ("NAT-MIB", "natGroupAddrMapNotifications"),
        ("NAT-MIB", "natGroupFragmentObjects"),
        ("NAT-MIB", "natGroupSubscriberObjects"),
        ("NAT-MIB", "natGroupSubscriberNotifications"))
)
if mibBuilder.loadTexts:
    natCGNCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    natCGNCompliance.setDescription("NATs that have 'Paired IP address pooling' and 'Receive Fragments Out of Order' behavior [RFC4787] and implement the objects in this group can claim this level of compliance. This level of compliance is to be expected of a CGN compliant with [RFC6888].")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "NAT-MIB",
    **{"NatProtocolType": NatProtocolType,
       "NatProtocolMap": NatProtocolMap,
       "NatAddrMapId": NatAddrMapId,
       "NatBindIdOrZero": NatBindIdOrZero,
       "NatBindId": NatBindId,
       "NatSessionId": NatSessionId,
       "NatBindMode": NatBindMode,
       "NatAssociationType": NatAssociationType,
       "NatTranslationEntity": NatTranslationEntity,
       "ProtocolNumber": ProtocolNumber,
       "NatPoolId": NatPoolId,
       "NatBehaviorType": NatBehaviorType,
       "NatPoolingType": NatPoolingType,
       "VlanIndexOrZero": VlanIndexOrZero,
       "SubscriberIndex": SubscriberIndex,
       "SubscriberIdentifierType": SubscriberIdentifierType,
       "SubsInterfaceIdRowIndex": SubsInterfaceIdRowIndex,
       "natMIB": natMIB,
       "natMIBNotifications": natMIBNotifications,
       "natPacketDiscard": natPacketDiscard,
       "natNotifPoolWatermarkLow": natNotifPoolWatermarkLow,
       "natNotifPoolWatermarkHigh": natNotifPoolWatermarkHigh,
       "natNotifMappings": natNotifMappings,
       "natNotifAddrMappings": natNotifAddrMappings,
       "natNotifSubscriberMappings": natNotifSubscriberMappings,
       "natMIBObjects": natMIBObjects,
       "natDefTimeouts": natDefTimeouts,
       "natBindDefIdleTimeout": natBindDefIdleTimeout,
       "natUdpDefIdleTimeout": natUdpDefIdleTimeout,
       "natIcmpDefIdleTimeout": natIcmpDefIdleTimeout,
       "natOtherDefIdleTimeout": natOtherDefIdleTimeout,
       "natTcpDefIdleTimeout": natTcpDefIdleTimeout,
       "natTcpDefNegTimeout": natTcpDefNegTimeout,
       "natNotifCtrl": natNotifCtrl,
       "natNotifThrottlingInterval": natNotifThrottlingInterval,
       "natInterfaceTable": natInterfaceTable,
       "natInterfaceEntry": natInterfaceEntry,
       "natInterfaceRealm": natInterfaceRealm,
       "natInterfaceServiceType": natInterfaceServiceType,
       "natInterfaceInTranslates": natInterfaceInTranslates,
       "natInterfaceOutTranslates": natInterfaceOutTranslates,
       "natInterfaceDiscards": natInterfaceDiscards,
       "natInterfaceStorageType": natInterfaceStorageType,
       "natInterfaceRowStatus": natInterfaceRowStatus,
       "natAddrMapTable": natAddrMapTable,
       "natAddrMapEntry": natAddrMapEntry,
       "natAddrMapIndex": natAddrMapIndex,
       "natAddrMapName": natAddrMapName,
       "natAddrMapEntryType": natAddrMapEntryType,
       "natAddrMapTranslationEntity": natAddrMapTranslationEntity,
       "natAddrMapLocalAddrType": natAddrMapLocalAddrType,
       "natAddrMapLocalAddrFrom": natAddrMapLocalAddrFrom,
       "natAddrMapLocalAddrTo": natAddrMapLocalAddrTo,
       "natAddrMapLocalPortFrom": natAddrMapLocalPortFrom,
       "natAddrMapLocalPortTo": natAddrMapLocalPortTo,
       "natAddrMapGlobalAddrType": natAddrMapGlobalAddrType,
       "natAddrMapGlobalAddrFrom": natAddrMapGlobalAddrFrom,
       "natAddrMapGlobalAddrTo": natAddrMapGlobalAddrTo,
       "natAddrMapGlobalPortFrom": natAddrMapGlobalPortFrom,
       "natAddrMapGlobalPortTo": natAddrMapGlobalPortTo,
       "natAddrMapProtocol": natAddrMapProtocol,
       "natAddrMapInTranslates": natAddrMapInTranslates,
       "natAddrMapOutTranslates": natAddrMapOutTranslates,
       "natAddrMapDiscards": natAddrMapDiscards,
       "natAddrMapAddrUsed": natAddrMapAddrUsed,
       "natAddrMapStorageType": natAddrMapStorageType,
       "natAddrMapRowStatus": natAddrMapRowStatus,
       "natAddrBindNumberOfEntries": natAddrBindNumberOfEntries,
       "natAddrBindTable": natAddrBindTable,
       "natAddrBindEntry": natAddrBindEntry,
       "natAddrBindLocalAddrType": natAddrBindLocalAddrType,
       "natAddrBindLocalAddr": natAddrBindLocalAddr,
       "natAddrBindGlobalAddrType": natAddrBindGlobalAddrType,
       "natAddrBindGlobalAddr": natAddrBindGlobalAddr,
       "natAddrBindId": natAddrBindId,
       "natAddrBindTranslationEntity": natAddrBindTranslationEntity,
       "natAddrBindType": natAddrBindType,
       "natAddrBindMapIndex": natAddrBindMapIndex,
       "natAddrBindSessions": natAddrBindSessions,
       "natAddrBindMaxIdleTime": natAddrBindMaxIdleTime,
       "natAddrBindCurrentIdleTime": natAddrBindCurrentIdleTime,
       "natAddrBindInTranslates": natAddrBindInTranslates,
       "natAddrBindOutTranslates": natAddrBindOutTranslates,
       "natAddrPortBindNumberOfEntries": natAddrPortBindNumberOfEntries,
       "natAddrPortBindTable": natAddrPortBindTable,
       "natAddrPortBindEntry": natAddrPortBindEntry,
       "natAddrPortBindLocalAddrType": natAddrPortBindLocalAddrType,
       "natAddrPortBindLocalAddr": natAddrPortBindLocalAddr,
       "natAddrPortBindLocalPort": natAddrPortBindLocalPort,
       "natAddrPortBindProtocol": natAddrPortBindProtocol,
       "natAddrPortBindGlobalAddrType": natAddrPortBindGlobalAddrType,
       "natAddrPortBindGlobalAddr": natAddrPortBindGlobalAddr,
       "natAddrPortBindGlobalPort": natAddrPortBindGlobalPort,
       "natAddrPortBindId": natAddrPortBindId,
       "natAddrPortBindTranslationEntity": natAddrPortBindTranslationEntity,
       "natAddrPortBindType": natAddrPortBindType,
       "natAddrPortBindMapIndex": natAddrPortBindMapIndex,
       "natAddrPortBindSessions": natAddrPortBindSessions,
       "natAddrPortBindMaxIdleTime": natAddrPortBindMaxIdleTime,
       "natAddrPortBindCurrentIdleTime": natAddrPortBindCurrentIdleTime,
       "natAddrPortBindInTranslates": natAddrPortBindInTranslates,
       "natAddrPortBindOutTranslates": natAddrPortBindOutTranslates,
       "natSessionTable": natSessionTable,
       "natSessionEntry": natSessionEntry,
       "natSessionIndex": natSessionIndex,
       "natSessionPrivateSrcEPBindId": natSessionPrivateSrcEPBindId,
       "natSessionPrivateSrcEPBindMode": natSessionPrivateSrcEPBindMode,
       "natSessionPrivateDstEPBindId": natSessionPrivateDstEPBindId,
       "natSessionPrivateDstEPBindMode": natSessionPrivateDstEPBindMode,
       "natSessionDirection": natSessionDirection,
       "natSessionUpTime": natSessionUpTime,
       "natSessionAddrMapIndex": natSessionAddrMapIndex,
       "natSessionProtocolType": natSessionProtocolType,
       "natSessionPrivateAddrType": natSessionPrivateAddrType,
       "natSessionPrivateSrcAddr": natSessionPrivateSrcAddr,
       "natSessionPrivateSrcPort": natSessionPrivateSrcPort,
       "natSessionPrivateDstAddr": natSessionPrivateDstAddr,
       "natSessionPrivateDstPort": natSessionPrivateDstPort,
       "natSessionPublicAddrType": natSessionPublicAddrType,
       "natSessionPublicSrcAddr": natSessionPublicSrcAddr,
       "natSessionPublicSrcPort": natSessionPublicSrcPort,
       "natSessionPublicDstAddr": natSessionPublicDstAddr,
       "natSessionPublicDstPort": natSessionPublicDstPort,
       "natSessionMaxIdleTime": natSessionMaxIdleTime,
       "natSessionCurrentIdleTime": natSessionCurrentIdleTime,
       "natSessionInTranslates": natSessionInTranslates,
       "natSessionOutTranslates": natSessionOutTranslates,
       "natProtocolTable": natProtocolTable,
       "natProtocolEntry": natProtocolEntry,
       "natProtocol": natProtocol,
       "natProtocolInTranslates": natProtocolInTranslates,
       "natProtocolOutTranslates": natProtocolOutTranslates,
       "natProtocolDiscards": natProtocolDiscards,
       "natInstanceTable": natInstanceTable,
       "natInstanceEntry": natInstanceEntry,
       "natInstanceIndex": natInstanceIndex,
       "natInstanceAlias": natInstanceAlias,
       "natCounters": natCounters,
       "natCountersTable": natCountersTable,
       "natCountersEntry": natCountersEntry,
       "natTranslations": natTranslations,
       "natOutOfPortErrors": natOutOfPortErrors,
       "natResourceErrors": natResourceErrors,
       "natQuotaDrops": natQuotaDrops,
       "natMappingCreations": natMappingCreations,
       "natMappingRemovals": natMappingRemovals,
       "natAddressMappingCreations": natAddressMappingCreations,
       "natAddressMappingRemovals": natAddressMappingRemovals,
       "natL4ProtocolTable": natL4ProtocolTable,
       "natL4ProtocolEntry": natL4ProtocolEntry,
       "natL4ProtocolNumber": natL4ProtocolNumber,
       "natL4ProtocolTranslations": natL4ProtocolTranslations,
       "natL4ProtocolOutOfPortErrors": natL4ProtocolOutOfPortErrors,
       "natL4ProtocolResourceErrors": natL4ProtocolResourceErrors,
       "natL4ProtocolQuotaDrops": natL4ProtocolQuotaDrops,
       "natL4ProtocolMappingCreations": natL4ProtocolMappingCreations,
       "natL4ProtocolMappingRemovals": natL4ProtocolMappingRemovals,
       "natLimitsTable": natLimitsTable,
       "natLimitsEntry": natLimitsEntry,
       "natLimitMappings": natLimitMappings,
       "natMappingsNotifyThreshold": natMappingsNotifyThreshold,
       "natLimitAddressMappings": natLimitAddressMappings,
       "natAddrMapNotifyThreshold": natAddrMapNotifyThreshold,
       "natLimitFragments": natLimitFragments,
       "natLimitSubscribers": natLimitSubscribers,
       "natPoolObjects": natPoolObjects,
       "natPoolTable": natPoolTable,
       "natPoolEntry": natPoolEntry,
       "natPoolIndex": natPoolIndex,
       "natPoolRealm": natPoolRealm,
       "natPoolWatermarkLow": natPoolWatermarkLow,
       "natPoolWatermarkHigh": natPoolWatermarkHigh,
       "natPoolPortMin": natPoolPortMin,
       "natPoolPortMax": natPoolPortMax,
       "natPoolRangeTable": natPoolRangeTable,
       "natPoolRangeEntry": natPoolRangeEntry,
       "natPoolRangePoolIndex": natPoolRangePoolIndex,
       "natPoolRangeType": natPoolRangeType,
       "natPoolRangeBegin": natPoolRangeBegin,
       "natPoolRangeEnd": natPoolRangeEnd,
       "natPoolRangeAllocations": natPoolRangeAllocations,
       "natPoolRangeDeallocations": natPoolRangeDeallocations,
       "natMapObjects": natMapObjects,
       "natMapIntAddrTable": natMapIntAddrTable,
       "natMapIntAddrEntry": natMapIntAddrEntry,
       "natMapIntAddrIntRealm": natMapIntAddrIntRealm,
       "natMapIntAddrExtRealm": natMapIntAddrExtRealm,
       "natMapIntAddrIntType": natMapIntAddrIntType,
       "natMapIntAddrInt": natMapIntAddrInt,
       "natMapIntAddrExtType": natMapIntAddrExtType,
       "natMapIntAddrExt": natMapIntAddrExt,
       "natMapIntAddrSubsIndex": natMapIntAddrSubsIndex,
       "natMappingTable": natMappingTable,
       "natMappingEntry": natMappingEntry,
       "natMappingProto": natMappingProto,
       "natMappingExtRealm": natMappingExtRealm,
       "natMappingExtAddressType": natMappingExtAddressType,
       "natMappingExtAddress": natMappingExtAddress,
       "natMappingExtPort": natMappingExtPort,
       "natMappingIntRealm": natMappingIntRealm,
       "natMappingIntAddressType": natMappingIntAddressType,
       "natMappingIntAddress": natMappingIntAddress,
       "natMappingIntPort": natMappingIntPort,
       "natMappingPool": natMappingPool,
       "natMappingMapBehavior": natMappingMapBehavior,
       "natMappingFilterBehavior": natMappingFilterBehavior,
       "natMappingAddressPooling": natMappingAddressPooling,
       "natMappingSubsIndex": natMappingSubsIndex,
       "natSubscribers": natSubscribers,
       "natSubscribersTable": natSubscribersTable,
       "natSubscribersEntry": natSubscribersEntry,
       "natSubscriberIndex": natSubscriberIndex,
       "natSubscriberIdentifierType": natSubscriberIdentifierType,
       "natSubscriberIntPrefixType": natSubscriberIntPrefixType,
       "natSubscriberIntPrefix": natSubscriberIntPrefix,
       "natSubscriberIntPrefixLength": natSubscriberIntPrefixLength,
       "natSubscriberRealm": natSubscriberRealm,
       "natSubscriberTranslations": natSubscriberTranslations,
       "natSubscriberOutOfPortErrors": natSubscriberOutOfPortErrors,
       "natSubscriberResourceErrors": natSubscriberResourceErrors,
       "natSubscriberQuotaDrops": natSubscriberQuotaDrops,
       "natSubscriberMappingCreations": natSubscriberMappingCreations,
       "natSubscriberMappingRemovals": natSubscriberMappingRemovals,
       "natSubscriberLimitMappings": natSubscriberLimitMappings,
       "natSubscriberMapNotifyThresh": natSubscriberMapNotifyThresh,
       "natSubscriberVlanIdentifier": natSubscriberVlanIdentifier,
       "natSubscriberVpnIdentifier": natSubscriberVpnIdentifier,
       "natSubscriberIPEncapsIdType": natSubscriberIPEncapsIdType,
       "natSubscriberIPEncapsIdAddr": natSubscriberIPEncapsIdAddr,
       "natSubsInterfaceIdentifierTable": natSubsInterfaceIdentifierTable,
       "natSubsInterfaceIdentifierEntry": natSubsInterfaceIdentifierEntry,
       "natSubsInterfaceIdSubsIndex": natSubsInterfaceIdSubsIndex,
       "natSubsInterfaceIdRowIndex": natSubsInterfaceIdRowIndex,
       "natSubsInterfaceIndex": natSubsInterfaceIndex,
       "natMIBConformance": natMIBConformance,
       "natMIBGroups": natMIBGroups,
       "natConfigGroup": natConfigGroup,
       "natTranslationGroup": natTranslationGroup,
       "natStatsInterfaceGroup": natStatsInterfaceGroup,
       "natStatsProtocolGroup": natStatsProtocolGroup,
       "natStatsAddrMapGroup": natStatsAddrMapGroup,
       "natMIBNotificationGroup": natMIBNotificationGroup,
       "natGroupStatelessObjects": natGroupStatelessObjects,
       "natGroupStatefulObjects": natGroupStatefulObjects,
       "natGroupAddrMapObjects": natGroupAddrMapObjects,
       "natGroupFragmentObjects": natGroupFragmentObjects,
       "natGroupBasicNotifications": natGroupBasicNotifications,
       "natGroupAddrMapNotifications": natGroupAddrMapNotifications,
       "natGroupSubscriberObjects": natGroupSubscriberObjects,
       "natGroupSubscriberNotifications": natGroupSubscriberNotifications,
       "natMIBCompliances": natMIBCompliances,
       "natMIBFullCompliance": natMIBFullCompliance,
       "natMIBReadOnlyCompliance": natMIBReadOnlyCompliance,
       "natBasicStatelessCompliance": natBasicStatelessCompliance,
       "natBasicStatefulCompliance": natBasicStatefulCompliance,
       "natAddrMapCompliance": natAddrMapCompliance,
       "natFragmentsCompliance": natFragmentsCompliance,
       "natCGNCompliance": natCGNCompliance}
)
