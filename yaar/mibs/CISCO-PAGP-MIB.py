# SNMP MIB module (CISCO-PAGP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PAGP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:55:55 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "InterfaceIndexOrZero")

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
 MacAddress,
 PhysAddress,
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoPagpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 98)
)
if mibBuilder.loadTexts:
    ciscoPagpMIB.setRevisions(
        ("2010-10-20 00:00",
         "2008-02-01 00:00",
         "2002-12-13 00:00",
         "2002-01-02 00:00",
         "1999-03-04 00:00",
         "1998-04-09 00:00")
    )
if mibBuilder.loadTexts:
    ciscoPagpMIB.setLastUpdated("201010200000Z")
if mibBuilder.loadTexts:
    ciscoPagpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPagpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-etherchan@cisco.com cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoPagpMIB.setDescription("The MIB module for configuration of Fast Etherchannel and the operation of the Port Aggregation Protocol (PAgP). These features allow two or more physical interfaces to be aggregated together to form a single agport. This agport behaves like a single interface with improved bandwidth and/or availability over each of its component physical interfaces. You can monitor interfaces, agports, and related statistics through the ifStackTable and ifTable entries.")


# Types definitions


# TEXTUAL-CONVENTIONS



class PagpGroupCapability(TextualConvention, Integer32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "The group-capability value of an interface. Indicates the ability of the interface to aggregate together with other interfaces to form aggregate links, or agports. The value of PagpGroupCapability has no meaning except by comparison (equal or not equal) to other PagpGroupCapability values for different interfaces (ifIndex values) having the same device (pagpDeviceId). If two different interfaces on the same device have the same PagpGroupCapability, then they are capable of being aggregated into the same agport. If they have different PagpGroupCapability values, then they cannot be aggregated together. The assignment of PagpGroupCapability values to the variables which use them can be made either by the network administrator or by the managed system, depending on the variable. One easily-used and understood means of assigning PagpGroupCapability values is to use, for each interface's PagpGroupCapability, the lowest ifIndex (in numerical value) of all of the intefaces with which this interface can aggregate. The use of this technique is not required. Therefore, when examining a variable using the PagpGroupCapability, the user must not assume that the values have any meaning, other than by comparison for equality with other interfaces' values on the same device. Note also that a single managed system may utilize multiple pagpDeviceId values. PagpGroupCapability values may be compared only among those interfaces with the same pagpDeviceId values."


class PagpEthcOperationMode(TextualConvention, Integer32):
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
        *(("off", 1),
          ("manual", 2),
          ("pagpOn", 3))
    )

    if mibBuilder.loadTexts:
        description = "The group-capability configuration operation mode of Fast Etherchannel on this interface: off(1) No aggregation of interfaces is allowed. manual(2) Aggregation is under control of the pagpGroupCapabilityConfiguration section; no PAgP protocol packets are sent, and any received are ignored. pagpOn(3) Aggregation is under control of the PAgP protocol. PAgP packets are sent on the interface and those received are acted upon. It is anticipated that further values of this textual convention may be defined as additional aggregation protocols are defined."


class PagpPortPriority(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "The priority of this interface for use as the active port of an aggregation operating in hot-standby mode. The highest numerical value indicates the most-desirable interface."


class PagpOperationMode(TextualConvention, Integer32):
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
        *(("desirable", 1),
          ("desirableSilent", 2),
          ("automatic", 3),
          ("automaticSilent", 4))
    )

    if mibBuilder.loadTexts:
        description = "The group-capability configuration operation mode of the PAgP protocol on this interface: desirable(1) aggregation is under control of the PAgP protocol. PAgP packets are sent on the interface and those received are acted upon. If no data packets are received on the interface, then the interface is never attached to an agport and cannot be used for data. desirableSilent(2) aggregation is under control of the PAgP protocol. PAgP packets are sent on the interface and those received are acted upon. If no data packets are received on the interface, then after some timeout period, the interface is attached, by itself, to an agport and can thus be used for data transmission. automatic(3) aggregation is under control of the PAgP protocol. PAgP packets are not sent on the interface until at least one PAgP packet is received which indicates that the sender is operating in desirable or desirableSilent mode. If no data packets are received on the interface, then the interface is never attached to an agport and cannot be used for data. automaticSilent(4) aggregation is under control of the PAgP protocol. PAgP packets are not sent on the interface until at least one PAgP packet is received which indicates that the sender is operating in desirable or desirableSilent mode. If no data packets are received on the interface, then after some timeout period, the interface is attached, by itself, to an agport and can thus be used for data transmission. The value of PagpOperationMode takes effect only when the value of pagpEthcOperationMode is pagpOn(3). If pagpEthcOperationMode has any other value, the operation of the PAgP protocol is disabled."


class PagpLearnMethod(TextualConvention, Integer32):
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
        *(("physPort", 1),
          ("agPort", 2),
          ("undefined", 3))
    )

    if mibBuilder.loadTexts:
        description = "Indicates the ability of this device to determine the input interface of an incoming data packet received on an aggregated interface. This serves as a request to the sending device for the use or avoidance of different means of assigning packets to the member interfaces of an aggregation. Three values are defined: physPort(1) This device claims to be unable to ignore the physical interface on which the packet is received. agPort(2) This device claims to be able to ignore the physical interface on which the packet is received. undefined(3) The learn method is unknown. This value is not allowed in some variables."


# MIB Managed Objects in the order of their OIDs

_CiscoPagpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoPagpMIBObjects = _CiscoPagpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1)
)
_PagpGroupCapabilityConfiguration_ObjectIdentity = ObjectIdentity
pagpGroupCapabilityConfiguration = _PagpGroupCapabilityConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1)
)
_PagpEtherChannelTable_Object = MibTable
pagpEtherChannelTable = _PagpEtherChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1, 1)
)
if mibBuilder.loadTexts:
    pagpEtherChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    pagpEtherChannelTable.setDescription("The pagpEtherChannelTable specifies, per physical interface, the Fast Etherchannel operational mode (off, manual, or protocol-controlled) and the capability of the interface to form aggregations. Interfaces that do not support Fast Etherchannel or PAgP do not have an entry in this table, nor do the agports, themselves.")
_PagpEtherChannelEntry_Object = MibTableRow
pagpEtherChannelEntry = _PagpEtherChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1, 1, 1)
)
pagpEtherChannelEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    pagpEtherChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    pagpEtherChannelEntry.setDescription("The entry describes the permitted interface aggregation. Entries are created by the managed system for each interface which supports Fast Etherchannel.")
_PagpEthcOperationMode_Type = PagpEthcOperationMode
_PagpEthcOperationMode_Object = MibTableColumn
pagpEthcOperationMode = _PagpEthcOperationMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1, 1, 1, 1),
    _PagpEthcOperationMode_Type()
)
pagpEthcOperationMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pagpEthcOperationMode.setStatus("current")
if mibBuilder.loadTexts:
    pagpEthcOperationMode.setDescription("The managed device will refuse a request to set pagpEthcOperationMode to the pagpOn(3) state if the device does not implement the PAgP protocol. The managed device will refuse to set pagpEthcOperationMode to manual(2) or pagpOn(3) if the values in the interface's pagpAdminGroupCapability variable is inconsistent with other interfaces' pagpAdminGroupCapability values.")
_PagpDeviceId_Type = MacAddress
_PagpDeviceId_Object = MibTableColumn
pagpDeviceId = _PagpDeviceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1, 1, 1, 2),
    _PagpDeviceId_Type()
)
pagpDeviceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpDeviceId.setStatus("current")
if mibBuilder.loadTexts:
    pagpDeviceId.setDescription("Uniquely identifies a device which implements Fast Etherchannel. The combination of pagpDeviceId and ifIndex must be unique over all interfaces in a network. pagpDeviceId typically identifies a device such as a bridge, router, or file server, but may be used to identify a smaller unit such as a single multi-interface circuit card.")
_PagpPhysGroupCapability_Type = PagpGroupCapability
_PagpPhysGroupCapability_Object = MibTableColumn
pagpPhysGroupCapability = _PagpPhysGroupCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1, 1, 1, 3),
    _PagpPhysGroupCapability_Type()
)
pagpPhysGroupCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpPhysGroupCapability.setStatus("current")
if mibBuilder.loadTexts:
    pagpPhysGroupCapability.setDescription("The values in pagpPhysGroupCapability indicate the aggregation capability of the underlying hardware. The speed, configuration, and status condition of the interface, e.g. ISL protocol on/off, ifOperStatus On/Off, full-/half-duplex, etc., does not affect the state of pagpPhysGroupCapability. Any number of interfaces with the same value of pagpPhysGroupCapability can be aggregated together manually.")
_PagpOperGroupCapability_Type = PagpGroupCapability
_PagpOperGroupCapability_Object = MibTableColumn
pagpOperGroupCapability = _PagpOperGroupCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1, 1, 1, 4),
    _PagpOperGroupCapability_Type()
)
pagpOperGroupCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpOperGroupCapability.setStatus("current")
if mibBuilder.loadTexts:
    pagpOperGroupCapability.setDescription("This variable informs the system administrator examining the Fast Etherchannel MIB of the capabilities of the current state of the interface's hardware to form agports. The pagpOperGroupCapability values are adjusted automatically by the managed system to reflect configuration changes, such as port speed or duplex mode, which can affect the ability of an interface to join agports. pagpOperGroupCapability reflects the ability to form aggregations; it does not specify whether the interface is or is not currently a member of such an aggregation. pagpOperGroupCapability values are chosen so that no two interfaces may be aggregated unless both pagpPhysGroupCapability and pagpAdminGroupCapability permit the aggregation, as well as the current configuration of the interfaces. pagpOperGroupCapability may change dynamically, as a result of the operation of automatic configuration protocols such as PAgP, in order to prevent illegal aggregations. When the PAgP protocol is enabled, then pagpOperGroupCapability is the value of the group capability being transmitted on this interface in PAgP packets.")
_PagpAdminGroupCapability_Type = PagpGroupCapability
_PagpAdminGroupCapability_Object = MibTableColumn
pagpAdminGroupCapability = _PagpAdminGroupCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1, 1, 1, 5),
    _PagpAdminGroupCapability_Type()
)
pagpAdminGroupCapability.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pagpAdminGroupCapability.setStatus("current")
if mibBuilder.loadTexts:
    pagpAdminGroupCapability.setDescription("pagpAdminGroupCapability is used by the network administrator to control the aggregation of interfaces into agports. The default value of pagpAdminGroupCapability is equal to the value of pagpPhysGroupCapability on that same interface. A pagpAdminGroupCapability may be set to restrict which interfaces may be aggregated. Any attempt to set an pagpAdminGroupCapability value that permits two interfaces to be aggregated together that are prohibited from being aggregated by the pagpPhysGroupCapability values will be refused. A given device may place consistency requirements on pagpAdminGroupCapability values that span multiple interfaces. For example, one may be changing interfaces 1-4 from group capabilities 1, 1, 1, 1 to group capabilities 1, 1, 3, 3. The capability vector 1, 1, 3, 1 may be illegal. The managed device will refuse a request to set a value in an interface's pagpAdminGroupCapability variable if: 1) that new value would result in an illegal combination of values; and 2) the interface being set does not have its pagpEthcOperationMode variable set to off(1). The pagpEthcOperationMode variable may be used to avoid illegal combinations of pagpAdminGroupCapability values. As long as a given interface's pagpEthcOperationMode is in the off state, any value may be set in that interface's pagpAdminGroupCapability variable. In the above example, the third interface could be disabled, the 3 could be written to the third and fourth interfaces, and the third interfaces re-enabled. The operating manuals of the managed device must be consulted to determine the legality of a given combination of pagpAdminGroupCapability values.")
_PagpPortPriority_Type = PagpPortPriority
_PagpPortPriority_Object = MibTableColumn
pagpPortPriority = _PagpPortPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1, 1, 1, 6),
    _PagpPortPriority_Type()
)
pagpPortPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pagpPortPriority.setStatus("current")
if mibBuilder.loadTexts:
    pagpPortPriority.setDescription("The priority of this interface relative to other interfaces when determining which interface is to be used in Hot Standby mode. Among all interfaces aggregated together with a single agport, the one with the highest numerical value of pagpPortPriority is selected for use. Default value is 128.")
_PagpLearnMethod_Type = PagpLearnMethod
_PagpLearnMethod_Object = MibTableColumn
pagpLearnMethod = _PagpLearnMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1, 1, 1, 7),
    _PagpLearnMethod_Type()
)
pagpLearnMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pagpLearnMethod.setStatus("current")
if mibBuilder.loadTexts:
    pagpLearnMethod.setDescription("This interface's learning method value. Specifies whether this device is able to learn the location of a source MAC address based on the agport on which it was received, agPort(2), or on the interface on which it was received, physPort(1). This value is relevant primarily to IEEE 802.1D transparent bridges. If a device does not associate recieved source MAC addresses with the interface on which it arrived, it should use the value agPort(2). The managed device will refuse an attempt to set the value of pagpLearnMethod to undefined(3). A particular device may support either physPort, agPort, or both.")
_PagpGroupIfIndex_Type = InterfaceIndexOrZero
_PagpGroupIfIndex_Object = MibTableColumn
pagpGroupIfIndex = _PagpGroupIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1, 1, 1, 8),
    _PagpGroupIfIndex_Type()
)
pagpGroupIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpGroupIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    pagpGroupIfIndex.setDescription("If pagpGroupIfIndex is 0, then the inteface is not aggregated to an agport, and is unavailable for normal data reception and transmission. If pagpGroupIfIndex equals the interface's own ifIndex, the interface is aggregated to itself, and behaves as a single interface (as if there were no Fast Etherchannel or PAgP). If pagpGroupIfIndex has any other value, then it must contain the ifIndex of an agport, and the interface is aggregated to that agport. The ifType of an agport is propVirtual(53).")


class _PagpDistributionProtocol_Type(Integer32):
    """Custom type pagpDistributionProtocol based on Integer32"""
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
        *(("ip", 1),
          ("mac", 2),
          ("port", 3),
          ("vlanIpPort", 4),
          ("vlanIp", 5),
          ("ipPort", 6))
    )


_PagpDistributionProtocol_Type.__name__ = "Integer32"
_PagpDistributionProtocol_Object = MibTableColumn
pagpDistributionProtocol = _PagpDistributionProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1, 1, 1, 9),
    _PagpDistributionProtocol_Type()
)
pagpDistributionProtocol.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pagpDistributionProtocol.setStatus("current")
if mibBuilder.loadTexts:
    pagpDistributionProtocol.setDescription("pagpDistributionProtocol controls the load balancing algorithms used on this interface's agport to distribute outgoing data frames among its component interfaces, such as IP address. Configuring pagpDistributionProtocol on this interface may result in having the same change on the other interfaces due to hardware architecture.")


class _PagpDistributionAddress_Type(Integer32):
    """Custom type pagpDistributionAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("source", 1),
          ("destination", 2),
          ("both", 3))
    )


_PagpDistributionAddress_Type.__name__ = "Integer32"
_PagpDistributionAddress_Object = MibTableColumn
pagpDistributionAddress = _PagpDistributionAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1, 1, 1, 10),
    _PagpDistributionAddress_Type()
)
pagpDistributionAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pagpDistributionAddress.setStatus("current")
if mibBuilder.loadTexts:
    pagpDistributionAddress.setDescription("pagpDistributionAddress controls the type of distribution on the configured pagpDistributionProtocol used on this interface's agport to distribute outgoing data frames among its component interfaces. For example if the pagpDistributionProtocol is configured as 'ip(1)' and the pagpDistributionAddress is configured as 'both(3)', then every frame with a given source and destination IP value pairs will be sent on the same interface. Configuring pagpDistributionAddress on this interface may result in having the same change on the other interfaces due to hardware architecture.")


class _PagpRate_Type(Integer32):
    """Custom type pagpRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("fast", 1),
          ("normal", 2))
    )


_PagpRate_Type.__name__ = "Integer32"
_PagpRate_Object = MibTableColumn
pagpRate = _PagpRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1, 1, 1, 11),
    _PagpRate_Type()
)
pagpRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pagpRate.setStatus("current")
if mibBuilder.loadTexts:
    pagpRate.setDescription("Specifies the rate at which the PAgP packets are transmitted on this interface. fast(1) : PAgP packets are transmitted at the fast rate on this interface. normal(2) : PAgP packets are transmitted at the normal rate on this interface.")


class _PagpInPacketTimeout_Type(Unsigned32):
    """Custom type pagpInPacketTimeout based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_PagpInPacketTimeout_Type.__name__ = "Unsigned32"
_PagpInPacketTimeout_Object = MibTableColumn
pagpInPacketTimeout = _PagpInPacketTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 1, 1, 1, 12),
    _PagpInPacketTimeout_Type()
)
pagpInPacketTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pagpInPacketTimeout.setStatus("current")
if mibBuilder.loadTexts:
    pagpInPacketTimeout.setUnits("Seconds")
if mibBuilder.loadTexts:
    pagpInPacketTimeout.setDescription("Specifies the earliest time at which received PAgP information packets are timed out.")
_PagpProtocol_ObjectIdentity = ObjectIdentity
pagpProtocol = _PagpProtocol_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2)
)
_PagpProtocolConfigTable_Object = MibTable
pagpProtocolConfigTable = _PagpProtocolConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1)
)
if mibBuilder.loadTexts:
    pagpProtocolConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    pagpProtocolConfigTable.setDescription("The table of per-interface Port Aggregation Protocol variables. Physical interfaces that support Fast Etherchannel and PAgP protocol have an entry in this table. If the value of pagpEthcOperationMode for the corresponding interface is off(1) or manual(2), then the the interface does not have any entries in this table.")
_PagpProtocolConfigEntry_Object = MibTableRow
pagpProtocolConfigEntry = _PagpProtocolConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1)
)
pagpProtocolConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    pagpProtocolConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    pagpProtocolConfigEntry.setDescription("The entry describes the operational state of the PAgP protocol on a particular physical interface. Entries in this table are for interfaces that support both Fast Etherchannel and PAgP protocol. The agport itself is not represented in this table.")
_PagpOperationMode_Type = PagpOperationMode
_PagpOperationMode_Object = MibTableColumn
pagpOperationMode = _PagpOperationMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 1),
    _PagpOperationMode_Type()
)
pagpOperationMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pagpOperationMode.setStatus("current")
if mibBuilder.loadTexts:
    pagpOperationMode.setDescription("Controls the operational mode of the PAgP protocol on this interface.")


class _PagpPortState_Type(Integer32):
    """Custom type pagpPortState based on Integer32"""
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
        *(("portDown", 1),
          ("portUp", 2),
          ("dataReceived", 3),
          ("upData", 4),
          ("pagpReceived", 5),
          ("biDirectional", 6),
          ("upPagp", 7),
          ("upMult", 8))
    )


_PagpPortState_Type.__name__ = "Integer32"
_PagpPortState_Object = MibTableColumn
pagpPortState = _PagpPortState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 2),
    _PagpPortState_Type()
)
pagpPortState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpPortState.setStatus("current")
if mibBuilder.loadTexts:
    pagpPortState.setDescription("The state of the PAgP state machine on this interface. Values: portDown(1) - interface's ifOperStatus is not Up; portUp(2) - interface's ifOperStatus is Up, no packets yet received; dataReceived(3) - data packets, but no PAgP packets, have been received; upData(4) - interface is aggregated, but no PAgP packets have been received; pagpReceived(5) - one or more PAgP packets have been received; biDirectional(6) - interface has passed PAgP packets in both directions; upPagp(7) - interface is aggregated by means of PAgP; upMult(8) - interface is aggregated to an agport, but connects to more than one external device.")
_PagpLastStateChange_Type = TimeStamp
_PagpLastStateChange_Object = MibTableColumn
pagpLastStateChange = _PagpLastStateChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 3),
    _PagpLastStateChange_Type()
)
pagpLastStateChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpLastStateChange.setStatus("current")
if mibBuilder.loadTexts:
    pagpLastStateChange.setDescription("Value of sysUpTime the last time that pagpPortState changed.")


class _PagpHelloFrequency_Type(Integer32):
    """Custom type pagpHelloFrequency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("fast", 1),
          ("slow", 2))
    )


_PagpHelloFrequency_Type.__name__ = "Integer32"
_PagpHelloFrequency_Object = MibTableColumn
pagpHelloFrequency = _PagpHelloFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 4),
    _PagpHelloFrequency_Type()
)
pagpHelloFrequency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpHelloFrequency.setStatus("current")
if mibBuilder.loadTexts:
    pagpHelloFrequency.setDescription("If pagpHelloFrequency is slow(2), this device uses a 105 second timer on this interface to time out receipt of PAgP packet. If fast(1), this device uses a 3.5 second timer. PAgP uses fast(1) by default. This value is set to slow(2) by action of the PAgP protocol.")
_PagpDistributionAlgorithm_Type = DisplayString
_PagpDistributionAlgorithm_Object = MibTableColumn
pagpDistributionAlgorithm = _PagpDistributionAlgorithm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 5),
    _PagpDistributionAlgorithm_Type()
)
pagpDistributionAlgorithm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpDistributionAlgorithm.setStatus("current")
if mibBuilder.loadTexts:
    pagpDistributionAlgorithm.setDescription("pagpDistributionAlgorithm describes, in human terms, the method used on this interface's agport to distribute outgoing data frames among its component interfaces. 'Source MAC address', 'Source and Destination MAC addresses', or 'IP flow: Source, Destination, protocol type' might be typical values for pagpDistributionAlgorithm. If the interface is not aggregated with an agport (pagpGroupIfIndex contains either 0 or the interface's own ifIndex), pagpDistributionAlgorithm may contain a DisplayString of length 0. See the managed device's operation manual to determine the exact meaning of the information supplied in this variable. A device may implement more than one algorithm; selecting among those algorithms is not possible within this MIB. The maximum length of this DisplayString is 255 octets.")


class _PagpPartnerCount_Type(Integer32):
    """Custom type pagpPartnerCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("one", 2),
          ("many", 3))
    )


_PagpPartnerCount_Type.__name__ = "Integer32"
_PagpPartnerCount_Object = MibTableColumn
pagpPartnerCount = _PagpPartnerCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 6),
    _PagpPartnerCount_Type()
)
pagpPartnerCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpPartnerCount.setStatus("current")
if mibBuilder.loadTexts:
    pagpPartnerCount.setDescription("The number of other devices known to be transmitting PAgP packets to this device on this physical interface. If pagpPartnerCount contains none(1), then the values of the remainder of the variables in this section are as defined by each variable for this case. If pagpPartnerCount contains one(2), then the values of the remainder of the variables in this section are valid. If pagpPartnerCount contains many(3), then the values of the remainder of the variables in this section reflect the last PAgP packet received. The values in this section are, in this case, unreliable, as they may change with the receipt of each new PAgP packet on this interface.")
_PagpPartnerDeviceId_Type = MacAddress
_PagpPartnerDeviceId_Object = MibTableColumn
pagpPartnerDeviceId = _PagpPartnerDeviceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 7),
    _PagpPartnerDeviceId_Type()
)
pagpPartnerDeviceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpPartnerDeviceId.setStatus("current")
if mibBuilder.loadTexts:
    pagpPartnerDeviceId.setDescription("MAC Address of the partner, obtained from the PAgP packet last received on this interface. Contains all 0 if pagpPartnerCount contains none(1).")
_PagpPartnerLearnMethod_Type = PagpLearnMethod
_PagpPartnerLearnMethod_Object = MibTableColumn
pagpPartnerLearnMethod = _PagpPartnerLearnMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 8),
    _PagpPartnerLearnMethod_Type()
)
pagpPartnerLearnMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpPartnerLearnMethod.setStatus("current")
if mibBuilder.loadTexts:
    pagpPartnerLearnMethod.setDescription("The value of the partner's pagpLearnMethod value, obtained from the PAgP packet last received on this interface. undefined(3) if pagpPartnerCount contains none(1).")
_PagpPartnerPortPriority_Type = PagpPortPriority
_PagpPartnerPortPriority_Object = MibTableColumn
pagpPartnerPortPriority = _PagpPartnerPortPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 9),
    _PagpPartnerPortPriority_Type()
)
pagpPartnerPortPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpPartnerPortPriority.setStatus("current")
if mibBuilder.loadTexts:
    pagpPartnerPortPriority.setDescription("The value of the partner's pagpPortPriority, obtained from the PAgP packet last received on this interface. 0 if pagpPartnerCount contains none(1).")
_PagpPartnerIfIndex_Type = InterfaceIndexOrZero
_PagpPartnerIfIndex_Object = MibTableColumn
pagpPartnerIfIndex = _PagpPartnerIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 10),
    _PagpPartnerIfIndex_Type()
)
pagpPartnerIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpPartnerIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    pagpPartnerIfIndex.setDescription("The value of the partner's ifIndex value, obtained from the PAgP packet last received on this interface. 0 if pagpPartnerCount contains none(1). Use CISCO-CDP-MIB cdpCacheTable to resolve the partner's IP Address and get ifTable information for this ifIndex.")
_PagpPartnerGroupCapability_Type = PagpGroupCapability
_PagpPartnerGroupCapability_Object = MibTableColumn
pagpPartnerGroupCapability = _PagpPartnerGroupCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 11),
    _PagpPartnerGroupCapability_Type()
)
pagpPartnerGroupCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpPartnerGroupCapability.setStatus("current")
if mibBuilder.loadTexts:
    pagpPartnerGroupCapability.setDescription("The value of the partner's pagpOperGroupCapability obtained from the PAgP packet last received on this interface. 0 if pagpPartnerCount contains none(1)")
_PagpPartnerGroupIfIndex_Type = InterfaceIndexOrZero
_PagpPartnerGroupIfIndex_Object = MibTableColumn
pagpPartnerGroupIfIndex = _PagpPartnerGroupIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 12),
    _PagpPartnerGroupIfIndex_Type()
)
pagpPartnerGroupIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpPartnerGroupIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    pagpPartnerGroupIfIndex.setDescription("The value of the partner's pagpGroupIfIndex obtained from the PAgP packet last received on this interface. 0 if pagpPartnerCount contains none(1).")
_PagpPartnerDeviceName_Type = DisplayString
_PagpPartnerDeviceName_Object = MibTableColumn
pagpPartnerDeviceName = _PagpPartnerDeviceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 13),
    _PagpPartnerDeviceName_Type()
)
pagpPartnerDeviceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpPartnerDeviceName.setStatus("current")
if mibBuilder.loadTexts:
    pagpPartnerDeviceName.setDescription("The DisplayString obtained from the PAgP packet last received on this interface. 0-length string if pagpPartnerCount contains none(1), or if no device name has been received. The value transmitted in a PAgP information packet should be the sysName value of the device sending the packet. The maximum size of this DisplayString is 255 octets.")
_PagpPartnerPortName_Type = DisplayString
_PagpPartnerPortName_Object = MibTableColumn
pagpPartnerPortName = _PagpPartnerPortName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 14),
    _PagpPartnerPortName_Type()
)
pagpPartnerPortName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpPartnerPortName.setStatus("current")
if mibBuilder.loadTexts:
    pagpPartnerPortName.setDescription("The DisplayString obtained from the PAgP packet last received on this interface. 0-length string if pagpPartnerCount contains none(1), or if no port name has been received. The value transmitted in a PAgP packet should be the ifName value of the interface on the device sending the packet. The maximum size of this DisplayString is 255 octets.")
_PagpPartnerAgportMACAddress_Type = MacAddress
_PagpPartnerAgportMACAddress_Object = MibTableColumn
pagpPartnerAgportMACAddress = _PagpPartnerAgportMACAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 1, 1, 15),
    _PagpPartnerAgportMACAddress_Type()
)
pagpPartnerAgportMACAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpPartnerAgportMACAddress.setStatus("current")
if mibBuilder.loadTexts:
    pagpPartnerAgportMACAddress.setDescription("The MacAddress obtained from the PAgP packet last received on this interface. All 0 if pagpPartnerCount contains none(1) or if no agport MacAddress has been received in a PAgP packet. If this value is not all 0, then the device sending the TLV is promising to use this MAC address, and only this MAC address, in all frames it sends on the agport.")
_PagpProtocolStatsTable_Object = MibTable
pagpProtocolStatsTable = _PagpProtocolStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 2)
)
if mibBuilder.loadTexts:
    pagpProtocolStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    pagpProtocolStatsTable.setDescription("The table of per-interface Port Aggregation Protocol statistics. The entries in this table are present only on an interface that is capable both of implementing Fast Etherchannel, and can be controlled by the PAgP protocol. The agport itself is not represented in this table.")
_PagpProtocolStatsEntry_Object = MibTableRow
pagpProtocolStatsEntry = _PagpProtocolStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 2, 1)
)
pagpProtocolStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    pagpProtocolStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    pagpProtocolStatsEntry.setDescription("The entry describes the accumulated statistics of the PAgP protocol operation on the aggregated interface.")
_PagpInPackets_Type = Counter32
_PagpInPackets_Object = MibTableColumn
pagpInPackets = _PagpInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 2, 1, 3),
    _PagpInPackets_Type()
)
pagpInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpInPackets.setStatus("current")
if mibBuilder.loadTexts:
    pagpInPackets.setUnits("packets")
if mibBuilder.loadTexts:
    pagpInPackets.setDescription("Number of PAgP information packets received on this interface.")
_PagpOutPackets_Type = Counter32
_PagpOutPackets_Object = MibTableColumn
pagpOutPackets = _PagpOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 2, 1, 4),
    _PagpOutPackets_Type()
)
pagpOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    pagpOutPackets.setUnits("packets")
if mibBuilder.loadTexts:
    pagpOutPackets.setDescription("Number of PAgP information packets transmitted on this interface.")
_PagpInFlushes_Type = Counter32
_PagpInFlushes_Object = MibTableColumn
pagpInFlushes = _PagpInFlushes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 2, 1, 5),
    _PagpInFlushes_Type()
)
pagpInFlushes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpInFlushes.setStatus("current")
if mibBuilder.loadTexts:
    pagpInFlushes.setUnits("packets")
if mibBuilder.loadTexts:
    pagpInFlushes.setDescription("Number of PAgP flush packets received and echoed on this interface not matching any pagpDeviceId belonging to the managed device. This counts PAgP flush packets originated by another device, and indicates that the other device 1) implements the PAgP flush feature, and 2) uses that feature to prevent mis-ordering data frames within an ordered stream.")
_PagpReturnedFlushes_Type = Counter32
_PagpReturnedFlushes_Object = MibTableColumn
pagpReturnedFlushes = _PagpReturnedFlushes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 2, 1, 6),
    _PagpReturnedFlushes_Type()
)
pagpReturnedFlushes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpReturnedFlushes.setStatus("current")
if mibBuilder.loadTexts:
    pagpReturnedFlushes.setUnits("packets")
if mibBuilder.loadTexts:
    pagpReturnedFlushes.setDescription("Number of PAgP flush packets received on this interface matching some pagpDeviceId belonging to this device. This counts PAgP flush packets which were originated by the managed device and returned to it by another device, and indicates that 1) the managed device implements the PAgP flush protocol; and 2) the other device correctly returns PAgP flush protocol packets.")
_PagpOutFlushes_Type = Counter32
_PagpOutFlushes_Object = MibTableColumn
pagpOutFlushes = _PagpOutFlushes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 2, 1, 7),
    _PagpOutFlushes_Type()
)
pagpOutFlushes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpOutFlushes.setStatus("current")
if mibBuilder.loadTexts:
    pagpOutFlushes.setUnits("packets")
if mibBuilder.loadTexts:
    pagpOutFlushes.setDescription("Number of PAgP flush packets generated on this interface. Does not count flush packets counted in pagpInFlushes and returned to the sender. If pagpOutFlushes is counting and pagpReturnedFlushes is not, the other device may not be returning PAgP flush packets.")
_PagpInErrors_Type = Counter32
_PagpInErrors_Object = MibTableColumn
pagpInErrors = _PagpInErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 1, 2, 2, 1, 8),
    _PagpInErrors_Type()
)
pagpInErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pagpInErrors.setStatus("current")
if mibBuilder.loadTexts:
    pagpInErrors.setUnits("packets")
if mibBuilder.loadTexts:
    pagpInErrors.setDescription("Number of packet received on this interface which were identified by the encapsulation as being PAgP packets (of any type, e.g. information or flush), but which were not valid packets because of length, version, number of TLVs, or an illegal value in an enumerated field.")
_CiscoPagpMIBConformance_ObjectIdentity = ObjectIdentity
ciscoPagpMIBConformance = _CiscoPagpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 3)
)
_CiscoPagpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoPagpMIBCompliances = _CiscoPagpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 3, 1)
)
_CiscoPagpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoPagpMIBGroups = _CiscoPagpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 3, 2)
)

# Managed Objects groups

ciscoPagpEthcGroupV1R1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 3, 2, 1)
)
ciscoPagpEthcGroupV1R1.setObjects(
      *(("CISCO-PAGP-MIB", "pagpEthcOperationMode"),
        ("CISCO-PAGP-MIB", "pagpDeviceId"),
        ("CISCO-PAGP-MIB", "pagpPhysGroupCapability"),
        ("CISCO-PAGP-MIB", "pagpOperGroupCapability"),
        ("CISCO-PAGP-MIB", "pagpAdminGroupCapability"),
        ("CISCO-PAGP-MIB", "pagpPortPriority"),
        ("CISCO-PAGP-MIB", "pagpLearnMethod"),
        ("CISCO-PAGP-MIB", "pagpGroupIfIndex"))
)
if mibBuilder.loadTexts:
    ciscoPagpEthcGroupV1R1.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoPagpEthcGroupV1R1.setDescription("The collection of objects which are used to configure and monitor the Fast Etherchannel operation and interface group-capability.")

ciscoPagpPagpGroupV1R1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 3, 2, 2)
)
ciscoPagpPagpGroupV1R1.setObjects(
      *(("CISCO-PAGP-MIB", "pagpOperationMode"),
        ("CISCO-PAGP-MIB", "pagpPortState"),
        ("CISCO-PAGP-MIB", "pagpLastStateChange"),
        ("CISCO-PAGP-MIB", "pagpHelloFrequency"),
        ("CISCO-PAGP-MIB", "pagpDistributionAlgorithm"),
        ("CISCO-PAGP-MIB", "pagpPartnerCount"),
        ("CISCO-PAGP-MIB", "pagpPartnerDeviceId"),
        ("CISCO-PAGP-MIB", "pagpPartnerLearnMethod"),
        ("CISCO-PAGP-MIB", "pagpPartnerPortPriority"),
        ("CISCO-PAGP-MIB", "pagpPartnerIfIndex"),
        ("CISCO-PAGP-MIB", "pagpPartnerGroupCapability"),
        ("CISCO-PAGP-MIB", "pagpPartnerGroupIfIndex"),
        ("CISCO-PAGP-MIB", "pagpPartnerDeviceName"),
        ("CISCO-PAGP-MIB", "pagpPartnerPortName"),
        ("CISCO-PAGP-MIB", "pagpPartnerAgportMACAddress"),
        ("CISCO-PAGP-MIB", "pagpInPackets"),
        ("CISCO-PAGP-MIB", "pagpOutPackets"),
        ("CISCO-PAGP-MIB", "pagpInFlushes"),
        ("CISCO-PAGP-MIB", "pagpReturnedFlushes"),
        ("CISCO-PAGP-MIB", "pagpOutFlushes"),
        ("CISCO-PAGP-MIB", "pagpInErrors"))
)
if mibBuilder.loadTexts:
    ciscoPagpPagpGroupV1R1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPagpPagpGroupV1R1.setDescription("The collection of objects which are used to configure and monitor the Port Aggregation Protocol (PAgP) for the automatic negotiation and configuration of Fast Etherchannel.")

ciscoPagpEthcGroupV2R2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 3, 2, 3)
)
ciscoPagpEthcGroupV2R2.setObjects(
      *(("CISCO-PAGP-MIB", "pagpEthcOperationMode"),
        ("CISCO-PAGP-MIB", "pagpDeviceId"),
        ("CISCO-PAGP-MIB", "pagpPhysGroupCapability"),
        ("CISCO-PAGP-MIB", "pagpOperGroupCapability"),
        ("CISCO-PAGP-MIB", "pagpAdminGroupCapability"),
        ("CISCO-PAGP-MIB", "pagpPortPriority"),
        ("CISCO-PAGP-MIB", "pagpLearnMethod"),
        ("CISCO-PAGP-MIB", "pagpGroupIfIndex"),
        ("CISCO-PAGP-MIB", "pagpDistributionProtocol"),
        ("CISCO-PAGP-MIB", "pagpDistributionAddress"))
)
if mibBuilder.loadTexts:
    ciscoPagpEthcGroupV2R2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPagpEthcGroupV2R2.setDescription("The collection of objects which are used to configure and monitor the Fast Etherchannel operation and interface group-capability.")

ciscoPagpRateAndTimeOutGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 3, 2, 4)
)
ciscoPagpRateAndTimeOutGroup.setObjects(
      *(("CISCO-PAGP-MIB", "pagpRate"),
        ("CISCO-PAGP-MIB", "pagpInPacketTimeout"))
)
if mibBuilder.loadTexts:
    ciscoPagpRateAndTimeOutGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPagpRateAndTimeOutGroup.setDescription("A collection of objects which provide the information about rate and timeout configuration for PAgP protocol on capable interfaces.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoPagpMIBComplianceV1R1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 3, 1, 1)
)
ciscoPagpMIBComplianceV1R1.setObjects(
      *(("CISCO-PAGP-MIB", "ciscoPagpEthcGroupV1R1"),
        ("CISCO-PAGP-MIB", "ciscoPagpPagpGroupV1R1"))
)
if mibBuilder.loadTexts:
    ciscoPagpMIBComplianceV1R1.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoPagpMIBComplianceV1R1.setDescription("Conformance statement for the Fast Ethernet and Port Aggregation Protocol MIB.")

ciscoPagpMIBComplianceV2R2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 3, 1, 2)
)
ciscoPagpMIBComplianceV2R2.setObjects(
      *(("CISCO-PAGP-MIB", "ciscoPagpEthcGroupV2R2"),
        ("CISCO-PAGP-MIB", "ciscoPagpPagpGroupV1R1"))
)
if mibBuilder.loadTexts:
    ciscoPagpMIBComplianceV2R2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoPagpMIBComplianceV2R2.setDescription("Conformance statement for the Fast Ethernet and Port Aggregation Protocol MIB.")

ciscoPagpMIBComplianceV3R3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 98, 3, 1, 3)
)
ciscoPagpMIBComplianceV3R3.setObjects(
      *(("CISCO-PAGP-MIB", "ciscoPagpEthcGroupV2R2"),
        ("CISCO-PAGP-MIB", "ciscoPagpPagpGroupV1R1"),
        ("CISCO-PAGP-MIB", "ciscoPagpRateAndTimeOutGroup"))
)
if mibBuilder.loadTexts:
    ciscoPagpMIBComplianceV3R3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPagpMIBComplianceV3R3.setDescription("Conformance statement for the Fast Ethernet and Port Aggregation Protocol MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PAGP-MIB",
    **{"PagpGroupCapability": PagpGroupCapability,
       "PagpEthcOperationMode": PagpEthcOperationMode,
       "PagpPortPriority": PagpPortPriority,
       "PagpOperationMode": PagpOperationMode,
       "PagpLearnMethod": PagpLearnMethod,
       "ciscoPagpMIB": ciscoPagpMIB,
       "ciscoPagpMIBObjects": ciscoPagpMIBObjects,
       "pagpGroupCapabilityConfiguration": pagpGroupCapabilityConfiguration,
       "pagpEtherChannelTable": pagpEtherChannelTable,
       "pagpEtherChannelEntry": pagpEtherChannelEntry,
       "pagpEthcOperationMode": pagpEthcOperationMode,
       "pagpDeviceId": pagpDeviceId,
       "pagpPhysGroupCapability": pagpPhysGroupCapability,
       "pagpOperGroupCapability": pagpOperGroupCapability,
       "pagpAdminGroupCapability": pagpAdminGroupCapability,
       "pagpPortPriority": pagpPortPriority,
       "pagpLearnMethod": pagpLearnMethod,
       "pagpGroupIfIndex": pagpGroupIfIndex,
       "pagpDistributionProtocol": pagpDistributionProtocol,
       "pagpDistributionAddress": pagpDistributionAddress,
       "pagpRate": pagpRate,
       "pagpInPacketTimeout": pagpInPacketTimeout,
       "pagpProtocol": pagpProtocol,
       "pagpProtocolConfigTable": pagpProtocolConfigTable,
       "pagpProtocolConfigEntry": pagpProtocolConfigEntry,
       "pagpOperationMode": pagpOperationMode,
       "pagpPortState": pagpPortState,
       "pagpLastStateChange": pagpLastStateChange,
       "pagpHelloFrequency": pagpHelloFrequency,
       "pagpDistributionAlgorithm": pagpDistributionAlgorithm,
       "pagpPartnerCount": pagpPartnerCount,
       "pagpPartnerDeviceId": pagpPartnerDeviceId,
       "pagpPartnerLearnMethod": pagpPartnerLearnMethod,
       "pagpPartnerPortPriority": pagpPartnerPortPriority,
       "pagpPartnerIfIndex": pagpPartnerIfIndex,
       "pagpPartnerGroupCapability": pagpPartnerGroupCapability,
       "pagpPartnerGroupIfIndex": pagpPartnerGroupIfIndex,
       "pagpPartnerDeviceName": pagpPartnerDeviceName,
       "pagpPartnerPortName": pagpPartnerPortName,
       "pagpPartnerAgportMACAddress": pagpPartnerAgportMACAddress,
       "pagpProtocolStatsTable": pagpProtocolStatsTable,
       "pagpProtocolStatsEntry": pagpProtocolStatsEntry,
       "pagpInPackets": pagpInPackets,
       "pagpOutPackets": pagpOutPackets,
       "pagpInFlushes": pagpInFlushes,
       "pagpReturnedFlushes": pagpReturnedFlushes,
       "pagpOutFlushes": pagpOutFlushes,
       "pagpInErrors": pagpInErrors,
       "ciscoPagpMIBConformance": ciscoPagpMIBConformance,
       "ciscoPagpMIBCompliances": ciscoPagpMIBCompliances,
       "ciscoPagpMIBComplianceV1R1": ciscoPagpMIBComplianceV1R1,
       "ciscoPagpMIBComplianceV2R2": ciscoPagpMIBComplianceV2R2,
       "ciscoPagpMIBComplianceV3R3": ciscoPagpMIBComplianceV3R3,
       "ciscoPagpMIBGroups": ciscoPagpMIBGroups,
       "ciscoPagpEthcGroupV1R1": ciscoPagpEthcGroupV1R1,
       "ciscoPagpPagpGroupV1R1": ciscoPagpPagpGroupV1R1,
       "ciscoPagpEthcGroupV2R2": ciscoPagpEthcGroupV2R2,
       "ciscoPagpRateAndTimeOutGroup": ciscoPagpRateAndTimeOutGroup}
)
