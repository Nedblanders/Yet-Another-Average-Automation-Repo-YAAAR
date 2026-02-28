# SNMP MIB module (CISCO-LWAPP-INTERFACE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-INTERFACE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:45:29 2026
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

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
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

ciscoLwappInterfaceMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 686)
)
if mibBuilder.loadTexts:
    ciscoLwappInterfaceMIB.setRevisions(
        ("2017-04-27 00:00",
         "2010-08-22 00:00",
         "2009-01-09 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLwappInterfaceMIB.setLastUpdated("201704270000Z")
if mibBuilder.loadTexts:
    ciscoLwappInterfaceMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappInterfaceMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappInterfaceMIB.setDescription("This MIB is intended to be implemented on all those devices operating as Central Controllers (CC) that terminate the Light Weight Access Point Protocol tunnel from Cisco Light-weight LWAPP Access Points. This MIB helps to manage the WLANs on the controller. The relationship between CC and the LWAPP APs can be depicted as follows: +......+ +......+ +......+ +......+ + + + + + + + + + CC + + CC + + CC + + CC + + + + + + + + + +......+ +......+ +......+ +......+ .. . . . .. . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + AP + + AP + + AP + + AP + + AP + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ . . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + MN + + MN + + MN + + MN + + MN + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ The LWAPP tunnel exists between the controller and the APs. The MNs communicate with the APs through the protocol defined by the 802.11 standard. LWAPP APs, upon bootup, discover and join one of the controllers and the controller pushes the configuration, that includes the WLAN parameters, to the LWAPP APs. The APs then encapsulate all the 802.11 frames from wireless clients inside LWAPP frames and forward the LWAPP frames to the controller. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends it to the controller to which it is logically connected to. Central Controller ( CC ) The central entity that terminates the LWAPP protocol tunnel from the LWAPP APs. Throughout this MIB, this entity also referred to as 'controller'. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the controllers. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. REFERENCE [1] Wireless LAN Medium Access Control ( MAC ) and Physical Layer ( PHY ) Specifications. [2] Draft-obara-capwap-lwapp-00.txt, IETF Light Weight Access Point Protocol")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappInterfaceMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappInterfaceMIBNotifs = _CiscoLwappInterfaceMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 0)
)
_CiscoLwappInterfaceMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappInterfaceMIBObjects = _CiscoLwappInterfaceMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1)
)
_CiscoLwappInterfaceConfig_ObjectIdentity = ObjectIdentity
ciscoLwappInterfaceConfig = _CiscoLwappInterfaceConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1)
)
_ClInterfaceConfigTable_Object = MibTable
clInterfaceConfigTable = _ClInterfaceConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1)
)
if mibBuilder.loadTexts:
    clInterfaceConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceConfigTable.setDescription("This table represents the configuration of all the interfaces, both the static and the dynamic interfaces, on the Wireless LAN Controller(WLC).")
_ClInterfaceConfigEntry_Object = MibTableRow
clInterfaceConfigEntry = _ClInterfaceConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1)
)
clInterfaceConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-INTERFACE-MIB", "clInterfaceName"),
)
if mibBuilder.loadTexts:
    clInterfaceConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceConfigEntry.setDescription("This object represents an entry in the clInterfaceConfigTable. Each entry in this corresponds to an interface, indicated by clInterfaceName.")


class _ClInterfaceName_Type(OctetString):
    """Custom type clInterfaceName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_ClInterfaceName_Type.__name__ = "OctetString"
_ClInterfaceName_Object = MibTableColumn
clInterfaceName = _ClInterfaceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 1),
    _ClInterfaceName_Type()
)
clInterfaceName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clInterfaceName.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceName.setDescription("This object represents the name of the interface on the controller.")


class _ClInterfaceWired_Type(TruthValue):
    """Custom type clInterfaceWired based on TruthValue"""
    defaultValue = 2


_ClInterfaceWired_Type.__name__ = "TruthValue"
_ClInterfaceWired_Object = MibTableColumn
clInterfaceWired = _ClInterfaceWired_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 2),
    _ClInterfaceWired_Type()
)
clInterfaceWired.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfaceWired.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceWired.setDescription("This object specifies whether the interface represented by clInterfaceName, will be used for the wireless clients that are connected to the WLC or will be used for the wired clients connected to the WLC. A value of 'true' indicates that, wired clients will be connected to this interface. A value of 'false' indicates that, wireless clients will be connected to this interface.")


class _ClInterfaceQuarantineVlanId_Type(Unsigned32):
    """Custom type clInterfaceQuarantineVlanId based on Unsigned32"""
    defaultValue = 0


_ClInterfaceQuarantineVlanId_Type.__name__ = "Unsigned32"
_ClInterfaceQuarantineVlanId_Object = MibTableColumn
clInterfaceQuarantineVlanId = _ClInterfaceQuarantineVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 3),
    _ClInterfaceQuarantineVlanId_Type()
)
clInterfaceQuarantineVlanId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfaceQuarantineVlanId.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceQuarantineVlanId.setDescription("This object specifies the quarantine VLAN id of the interface. If the value is zero,then it means the interface is non-quarantine and the client traffic through this interface need not pass through any security checks. If the value is non-zero, then it means the interface is quarantine and the client traffic through this interface should pass through the security check and there should be an access VLAN mapped to this quarantine VLAN id, in the security device.")


class _ClInterfaceDhcpOpt82Enabled_Type(TruthValue):
    """Custom type clInterfaceDhcpOpt82Enabled based on TruthValue"""
    defaultValue = 2


_ClInterfaceDhcpOpt82Enabled_Type.__name__ = "TruthValue"
_ClInterfaceDhcpOpt82Enabled_Object = MibTableColumn
clInterfaceDhcpOpt82Enabled = _ClInterfaceDhcpOpt82Enabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 4),
    _ClInterfaceDhcpOpt82Enabled_Type()
)
clInterfaceDhcpOpt82Enabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfaceDhcpOpt82Enabled.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceDhcpOpt82Enabled.setDescription("This object specifies whether the interface represented by clInterfaceName, has DHCP Option 82 enabled on it or not. A value of 'true' indicates that, DHCP option 82 is enabled for this interface. A value of 'false' indicates that, DHCP option 82 is disabled for this interface.")


class _ClInterfaceDhcpProxyMode_Type(Integer32):
    """Custom type clInterfaceDhcpProxyMode based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("global", 0),
          ("enabled", 1),
          ("disabled", 2))
    )


_ClInterfaceDhcpProxyMode_Type.__name__ = "Integer32"
_ClInterfaceDhcpProxyMode_Object = MibTableColumn
clInterfaceDhcpProxyMode = _ClInterfaceDhcpProxyMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 5),
    _ClInterfaceDhcpProxyMode_Type()
)
clInterfaceDhcpProxyMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfaceDhcpProxyMode.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceDhcpProxyMode.setDescription("This object specifies DHCP proxy mode on the interface, which overrides the global DHCP proxy mode. There are three modes as below: A value of global indicates that, use the global DHCP proxy mode on WLC. A value of enabled indicates that, DHCP proxy mode enabled on the interface. A value of disabled indicates that, DHCP proxy mode disabled (bridging) on the interface.")
_ClInterfaceMdnsProfileName_Type = SnmpAdminString
_ClInterfaceMdnsProfileName_Object = MibTableColumn
clInterfaceMdnsProfileName = _ClInterfaceMdnsProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 6),
    _ClInterfaceMdnsProfileName_Type()
)
clInterfaceMdnsProfileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfaceMdnsProfileName.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceMdnsProfileName.setDescription("This object specifies the name of the MDNS profile added on the Interface.")


class _ClInterfaceNasId_Type(SnmpAdminString):
    """Custom type clInterfaceNasId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 31),
    )


_ClInterfaceNasId_Type.__name__ = "SnmpAdminString"
_ClInterfaceNasId_Object = MibTableColumn
clInterfaceNasId = _ClInterfaceNasId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 7),
    _ClInterfaceNasId_Type()
)
clInterfaceNasId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfaceNasId.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceNasId.setDescription("This object specifies the NAS-ID of the interface. NAS-ID string is sent to radius server by WLC (as radius client) via authentication request, which can be used to classify users to different groups then radius server can reply a customized authentication response.")


class _ClInterfaceMappingRedPort_Type(TruthValue):
    """Custom type clInterfaceMappingRedPort based on TruthValue"""
    defaultValue = 2


_ClInterfaceMappingRedPort_Type.__name__ = "TruthValue"
_ClInterfaceMappingRedPort_Object = MibTableColumn
clInterfaceMappingRedPort = _ClInterfaceMappingRedPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 8),
    _ClInterfaceMappingRedPort_Type()
)
clInterfaceMappingRedPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfaceMappingRedPort.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceMappingRedPort.setDescription("This object specifies whether the interface represented by clInterfaceName, has mapping to redundancy port. A value of 'true' indicates that, redundancy port mapped to interface. A value of 'false' indicates that, redundancy port not mapped to interface.")
_ClInterfacePrimaryIPv6AddrType_Type = InetAddressType
_ClInterfacePrimaryIPv6AddrType_Object = MibTableColumn
clInterfacePrimaryIPv6AddrType = _ClInterfacePrimaryIPv6AddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 9),
    _ClInterfacePrimaryIPv6AddrType_Type()
)
clInterfacePrimaryIPv6AddrType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfacePrimaryIPv6AddrType.setStatus("current")
if mibBuilder.loadTexts:
    clInterfacePrimaryIPv6AddrType.setDescription("This object specifies the address type of the interface.")
_ClInterfacePrimaryIPv6Addr_Type = InetAddress
_ClInterfacePrimaryIPv6Addr_Object = MibTableColumn
clInterfacePrimaryIPv6Addr = _ClInterfacePrimaryIPv6Addr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 10),
    _ClInterfacePrimaryIPv6Addr_Type()
)
clInterfacePrimaryIPv6Addr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfacePrimaryIPv6Addr.setStatus("current")
if mibBuilder.loadTexts:
    clInterfacePrimaryIPv6Addr.setDescription("This object specifies address of the interface. This parameter depends on prefix length and IPv6 gate way address. All these parameters need to be set together.")


class _ClInterfacePrimaryPrefixLen_Type(Unsigned32):
    """Custom type clInterfacePrimaryPrefixLen based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_ClInterfacePrimaryPrefixLen_Type.__name__ = "Unsigned32"
_ClInterfacePrimaryPrefixLen_Object = MibTableColumn
clInterfacePrimaryPrefixLen = _ClInterfacePrimaryPrefixLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 11),
    _ClInterfacePrimaryPrefixLen_Type()
)
clInterfacePrimaryPrefixLen.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfacePrimaryPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    clInterfacePrimaryPrefixLen.setDescription("This object specifies the prefix length for interface Ipv6 address. This parameter should be set along with the primary IPv6 address")
_ClInterfacePrimaryIPv6GatewayType_Type = InetAddressType
_ClInterfacePrimaryIPv6GatewayType_Object = MibTableColumn
clInterfacePrimaryIPv6GatewayType = _ClInterfacePrimaryIPv6GatewayType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 12),
    _ClInterfacePrimaryIPv6GatewayType_Type()
)
clInterfacePrimaryIPv6GatewayType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfacePrimaryIPv6GatewayType.setStatus("current")
if mibBuilder.loadTexts:
    clInterfacePrimaryIPv6GatewayType.setDescription("This object specifies gateway address type of the interface.")
_ClInterfacePrimaryIPv6Gateway_Type = InetAddress
_ClInterfacePrimaryIPv6Gateway_Object = MibTableColumn
clInterfacePrimaryIPv6Gateway = _ClInterfacePrimaryIPv6Gateway_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 13),
    _ClInterfacePrimaryIPv6Gateway_Type()
)
clInterfacePrimaryIPv6Gateway.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfacePrimaryIPv6Gateway.setStatus("current")
if mibBuilder.loadTexts:
    clInterfacePrimaryIPv6Gateway.setDescription("This object specifies gateway address of the interface. This parameter should be set along with the IPv6 primary address.")


class _ClInterfaceIPv6AclName_Type(SnmpAdminString):
    """Custom type clInterfaceIPv6AclName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_ClInterfaceIPv6AclName_Type.__name__ = "SnmpAdminString"
_ClInterfaceIPv6AclName_Object = MibTableColumn
clInterfaceIPv6AclName = _ClInterfaceIPv6AclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 14),
    _ClInterfaceIPv6AclName_Type()
)
clInterfaceIPv6AclName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfaceIPv6AclName.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceIPv6AclName.setDescription("This object specifies name of the IPV6 ACL applied to the interface. This attribute is applicable only to the management interface and other dynamic interfaces. If it is required to remove the ACL name for an interface, it should be set to an empty string.")
_ClInterfaceLinkLocalIDType_Type = InetAddressType
_ClInterfaceLinkLocalIDType_Object = MibTableColumn
clInterfaceLinkLocalIDType = _ClInterfaceLinkLocalIDType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 15),
    _ClInterfaceLinkLocalIDType_Type()
)
clInterfaceLinkLocalIDType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clInterfaceLinkLocalIDType.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceLinkLocalIDType.setDescription("This object represents link local address type of the interface.")
_ClInterfaceLinkLocalID_Type = InetAddress
_ClInterfaceLinkLocalID_Object = MibTableColumn
clInterfaceLinkLocalID = _ClInterfaceLinkLocalID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 16),
    _ClInterfaceLinkLocalID_Type()
)
clInterfaceLinkLocalID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clInterfaceLinkLocalID.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceLinkLocalID.setDescription("This object represents link local address of the interface.")


class _ClInterfaceIPv6SLAAC_Type(TruthValue):
    """Custom type clInterfaceIPv6SLAAC based on TruthValue"""
    defaultValue = 2


_ClInterfaceIPv6SLAAC_Type.__name__ = "TruthValue"
_ClInterfaceIPv6SLAAC_Object = MibTableColumn
clInterfaceIPv6SLAAC = _ClInterfaceIPv6SLAAC_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 17),
    _ClInterfaceIPv6SLAAC_Type()
)
clInterfaceIPv6SLAAC.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfaceIPv6SLAAC.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceIPv6SLAAC.setDescription("This object specifies the stateless address auto configuration(SLAAC) status of the interface. This applies only to the service port interface. A value of 'true' indicates that, SLAAC for the interface is enabled. A value of 'false' indicates that, SLAAC for the interface is disabled.")


class _ClInterfaceLinkSelectEnabled_Type(TruthValue):
    """Custom type clInterfaceLinkSelectEnabled based on TruthValue"""
    defaultValue = 2


_ClInterfaceLinkSelectEnabled_Type.__name__ = "TruthValue"
_ClInterfaceLinkSelectEnabled_Object = MibTableColumn
clInterfaceLinkSelectEnabled = _ClInterfaceLinkSelectEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 18),
    _ClInterfaceLinkSelectEnabled_Type()
)
clInterfaceLinkSelectEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfaceLinkSelectEnabled.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceLinkSelectEnabled.setDescription("This object specifies whether the interface represented by clInterfaceName, has DHCP option 82 link select enabled or disabled. A value of 'true' indicates that, DHCP option 82 link select is enabled. A value of 'false' indicates that, DHCP option 82 link select is disabled.")
_ClInterfaceLinkSelectRelaySrcIntf_Type = SnmpAdminString
_ClInterfaceLinkSelectRelaySrcIntf_Object = MibTableColumn
clInterfaceLinkSelectRelaySrcIntf = _ClInterfaceLinkSelectRelaySrcIntf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 19),
    _ClInterfaceLinkSelectRelaySrcIntf_Type()
)
clInterfaceLinkSelectRelaySrcIntf.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfaceLinkSelectRelaySrcIntf.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceLinkSelectRelaySrcIntf.setDescription("This object specifies the name of the source interface for DHCP opt82 link select.")


class _ClInterfaceVpnSelectEnabled_Type(TruthValue):
    """Custom type clInterfaceVpnSelectEnabled based on TruthValue"""
    defaultValue = 2


_ClInterfaceVpnSelectEnabled_Type.__name__ = "TruthValue"
_ClInterfaceVpnSelectEnabled_Object = MibTableColumn
clInterfaceVpnSelectEnabled = _ClInterfaceVpnSelectEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 20),
    _ClInterfaceVpnSelectEnabled_Type()
)
clInterfaceVpnSelectEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfaceVpnSelectEnabled.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceVpnSelectEnabled.setDescription("This object specifies whether the interface represented by clInterfaceName, has DHCP option 82 VPN select enabled or disabled. A value of 'true' indicates that, DHCP option 82 VPN select is enabled. A value of 'false' indicates that, DHCP option 82 VPN select is disabled.")
_ClInterfaceVpnSelectVpnId_Type = SnmpAdminString
_ClInterfaceVpnSelectVpnId_Object = MibTableColumn
clInterfaceVpnSelectVpnId = _ClInterfaceVpnSelectVpnId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 21),
    _ClInterfaceVpnSelectVpnId_Type()
)
clInterfaceVpnSelectVpnId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfaceVpnSelectVpnId.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceVpnSelectVpnId.setDescription("This object specifies the Vpn Id of DHCP option 82 for VPN select, The VPN-ID is sequence of 7 octets, 3 octet VPN authority organizationally unique identifier, followed by 4 octet VPN index identifying VPN according to OUI")
_ClInterfaceVpnselectVrfName_Type = SnmpAdminString
_ClInterfaceVpnselectVrfName_Object = MibTableColumn
clInterfaceVpnselectVrfName = _ClInterfaceVpnselectVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 22),
    _ClInterfaceVpnselectVrfName_Type()
)
clInterfaceVpnselectVrfName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clInterfaceVpnselectVrfName.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceVpnselectVrfName.setDescription("This object specifies the DHCP opt 82 VrfName for the VPN Select.")


class _ClInterfacePrimaryIpv6AddrStatus_Type(Integer32):
    """Custom type clInterfacePrimaryIpv6AddrStatus based on Integer32"""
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("creating", 2),
          ("tentative", 3),
          ("incomplete", 4),
          ("verify", 5),
          ("reachable", 6),
          ("stale", 7),
          ("down", 8),
          ("unknown", 9),
          ("dad", 10))
    )


_ClInterfacePrimaryIpv6AddrStatus_Type.__name__ = "Integer32"
_ClInterfacePrimaryIpv6AddrStatus_Object = MibTableColumn
clInterfacePrimaryIpv6AddrStatus = _ClInterfacePrimaryIpv6AddrStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 23),
    _ClInterfacePrimaryIpv6AddrStatus_Type()
)
clInterfacePrimaryIpv6AddrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clInterfacePrimaryIpv6AddrStatus.setStatus("current")
if mibBuilder.loadTexts:
    clInterfacePrimaryIpv6AddrStatus.setDescription("This object represents the uniqueness of IPv6 address assigned status. A value of none(1) indicates that, assigned status is none, A value of creating(2)indicates that, assigned status is creating, A value of tentative(3)indicates that, assigned status is tentative, A value of incomplete(4)indicates that, assigned status is incomplete, A value of verify(5)indicates that, assigned status is verify, A value of reachable(6)indicates that, assigned status is reachable, A value of stale(7)indicates that, assigned status is stale, A value of down(8) indicates that, assigned status is down, A value of unknown(9)indicates that, assigned status is unknown, A value of dad(10)indicates that, duplicate address detection(dad).")


class _ClInterfaceLinkLocalIpv6AddrStatus_Type(Integer32):
    """Custom type clInterfaceLinkLocalIpv6AddrStatus based on Integer32"""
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("creating", 2),
          ("tentative", 3),
          ("incomplete", 4),
          ("verify", 5),
          ("reachable", 6),
          ("stale", 7),
          ("down", 8),
          ("unknown", 9),
          ("dad", 10))
    )


_ClInterfaceLinkLocalIpv6AddrStatus_Type.__name__ = "Integer32"
_ClInterfaceLinkLocalIpv6AddrStatus_Object = MibTableColumn
clInterfaceLinkLocalIpv6AddrStatus = _ClInterfaceLinkLocalIpv6AddrStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 1, 1, 24),
    _ClInterfaceLinkLocalIpv6AddrStatus_Type()
)
clInterfaceLinkLocalIpv6AddrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clInterfaceLinkLocalIpv6AddrStatus.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceLinkLocalIpv6AddrStatus.setDescription("This objest represents the uniqueness of link local IPv6 address assigned status A value of none(1) indicates that, assigned status is none, A value of creating(2)indicates that, assigned status is creating, A value of tentative(3)indicates that, assigned status is tentative, A value of incomplete(4)indicates that, assigned status is incomplete, A value of verify(5)indicates that, assigned status is verify, A value of reachable(6)indicates that, assigned status is reachable, A value of stale(7)indicates that, assigned status is stale, A value of down(8) indicates that, assigned status is down, A value of unknown(9)indicates that, assigned status is unknown, A value of dad(10)indicates that, duplicate address detection(dad).")
_ClInterfaceGroupsConfigTable_Object = MibTable
clInterfaceGroupsConfigTable = _ClInterfaceGroupsConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 2)
)
if mibBuilder.loadTexts:
    clInterfaceGroupsConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceGroupsConfigTable.setDescription("This table is used to maintain the interface groups. An interface group is a logical grouping of interfaces with unique VLAN ids.")
_ClInterfaceGroupsConfigEntry_Object = MibTableRow
clInterfaceGroupsConfigEntry = _ClInterfaceGroupsConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 2, 1)
)
clInterfaceGroupsConfigEntry.setIndexNames(
    (0, "CISCO-LWAPP-INTERFACE-MIB", "clInterfaceGroupName"),
)
if mibBuilder.loadTexts:
    clInterfaceGroupsConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceGroupsConfigEntry.setDescription("This object represents an entry in clInterfaceGroupsConfigTable. Entries can be added or deleted by explicit management action by NMS or by user console.")
_ClInterfaceGroupName_Type = SnmpAdminString
_ClInterfaceGroupName_Object = MibTableColumn
clInterfaceGroupName = _ClInterfaceGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 2, 1, 1),
    _ClInterfaceGroupName_Type()
)
clInterfaceGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clInterfaceGroupName.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceGroupName.setDescription("This object represents the name assigned to identify the interface group.")
_ClInterfaceGroupDescr_Type = SnmpAdminString
_ClInterfaceGroupDescr_Object = MibTableColumn
clInterfaceGroupDescr = _ClInterfaceGroupDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 2, 1, 2),
    _ClInterfaceGroupDescr_Type()
)
clInterfaceGroupDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clInterfaceGroupDescr.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceGroupDescr.setDescription("This object specifies the description of interface group.")
_ClInterfaceGroupIsQuarantine_Type = TruthValue
_ClInterfaceGroupIsQuarantine_Object = MibTableColumn
clInterfaceGroupIsQuarantine = _ClInterfaceGroupIsQuarantine_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 2, 1, 3),
    _ClInterfaceGroupIsQuarantine_Type()
)
clInterfaceGroupIsQuarantine.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clInterfaceGroupIsQuarantine.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceGroupIsQuarantine.setDescription("This object represents whether the interface group has quarantine interfaces. A value of 'true' indicates that, the interface group has quarantine interfaces. A value of 'false' indicates that, the group has nonquarantine interfaces.")
_ClInterfaceGroupRowStatus_Type = RowStatus
_ClInterfaceGroupRowStatus_Object = MibTableColumn
clInterfaceGroupRowStatus = _ClInterfaceGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 2, 1, 4),
    _ClInterfaceGroupRowStatus_Type()
)
clInterfaceGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clInterfaceGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceGroupRowStatus.setDescription("This object represents status column for this row and used to create and delete specific instances of rows in this table.")
_ClInterfaceGroupMdnsProfileName_Type = SnmpAdminString
_ClInterfaceGroupMdnsProfileName_Object = MibTableColumn
clInterfaceGroupMdnsProfileName = _ClInterfaceGroupMdnsProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 2, 1, 5),
    _ClInterfaceGroupMdnsProfileName_Type()
)
clInterfaceGroupMdnsProfileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clInterfaceGroupMdnsProfileName.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceGroupMdnsProfileName.setDescription("This object specifies the name of the MDNS profile added on the interface group.")


class _ClInterfaceGroupFailDetectMode_Type(Integer32):
    """Custom type clInterfaceGroupFailDetectMode based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("aggressive", 0),
          ("nonaggressive", 1))
    )


_ClInterfaceGroupFailDetectMode_Type.__name__ = "Integer32"
_ClInterfaceGroupFailDetectMode_Object = MibTableColumn
clInterfaceGroupFailDetectMode = _ClInterfaceGroupFailDetectMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 2, 1, 6),
    _ClInterfaceGroupFailDetectMode_Type()
)
clInterfaceGroupFailDetectMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clInterfaceGroupFailDetectMode.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceGroupFailDetectMode.setDescription("This object specifies the mode of failure detection (dirty interface logic)in the interface group when a client fails to get an IP address from a VLAN. 'aggressive' - mark an interface dirty if three failure attempts get reported 'nonaggressive' - mark an interface dirty only if failure attempts are reported by three or more different clients")
_ClInterfaceGroupsMappingTable_Object = MibTable
clInterfaceGroupsMappingTable = _ClInterfaceGroupsMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 3)
)
if mibBuilder.loadTexts:
    clInterfaceGroupsMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceGroupsMappingTable.setDescription("This table represents the mapping between the interface and the interface group.")
_ClInterfaceGroupsMappingEntry_Object = MibTableRow
clInterfaceGroupsMappingEntry = _ClInterfaceGroupsMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 3, 1)
)
clInterfaceGroupsMappingEntry.setIndexNames(
    (0, "CISCO-LWAPP-INTERFACE-MIB", "clInterfaceGroupName"),
    (0, "CISCO-LWAPP-INTERFACE-MIB", "clInterfaceName"),
)
if mibBuilder.loadTexts:
    clInterfaceGroupsMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceGroupsMappingEntry.setDescription("This object represents an entry in clInterfaceGroupsMappingTable. Each entry in this can be added or deleted by explicit management action by NMS or by user console.")
_ClInterfaceGroupMappingRowStatus_Type = RowStatus
_ClInterfaceGroupMappingRowStatus_Object = MibTableColumn
clInterfaceGroupMappingRowStatus = _ClInterfaceGroupMappingRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 1, 3, 1, 1),
    _ClInterfaceGroupMappingRowStatus_Type()
)
clInterfaceGroupMappingRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clInterfaceGroupMappingRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clInterfaceGroupMappingRowStatus.setDescription("This object represents status column for this row and used to create and delete specific instances of rows in this table.")
_CiscoLwappInterfaceInfo_ObjectIdentity = ObjectIdentity
ciscoLwappInterfaceInfo = _CiscoLwappInterfaceInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 2)
)
_CLInterfaceTable_Object = MibTable
cLInterfaceTable = _CLInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cLInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    cLInterfaceTable.setDescription("This table represents the information about all the interfaces, both the static and the dynamic interfaces, on the Wireless LAN Controller(WLC).")
_CLInterfaceEntry_Object = MibTableRow
cLInterfaceEntry = _CLInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 2, 1, 1)
)
cLInterfaceEntry.setIndexNames(
    (0, "CISCO-LWAPP-INTERFACE-MIB", "clInterfaceName"),
)
if mibBuilder.loadTexts:
    cLInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLInterfaceEntry.setDescription("Each entry in this table provides information about one interface on the WLC.")
_CLInterfacePreviousAddressType_Type = InetAddressType
_CLInterfacePreviousAddressType_Object = MibTableColumn
cLInterfacePreviousAddressType = _CLInterfacePreviousAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 2, 1, 1, 1),
    _CLInterfacePreviousAddressType_Type()
)
cLInterfacePreviousAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLInterfacePreviousAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cLInterfacePreviousAddressType.setDescription("This object represents the previous type of the interface's address on the controller.")
_CLInterfacePreviousAddress_Type = InetAddress
_CLInterfacePreviousAddress_Object = MibTableColumn
cLInterfacePreviousAddress = _CLInterfacePreviousAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 2, 1, 1, 2),
    _CLInterfacePreviousAddress_Type()
)
cLInterfacePreviousAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLInterfacePreviousAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLInterfacePreviousAddress.setDescription("This object represents the previous address of the interface on the controller.")
_CLInterfaceCurrentAddressType_Type = InetAddressType
_CLInterfaceCurrentAddressType_Object = MibTableColumn
cLInterfaceCurrentAddressType = _CLInterfaceCurrentAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 2, 1, 1, 3),
    _CLInterfaceCurrentAddressType_Type()
)
cLInterfaceCurrentAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLInterfaceCurrentAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cLInterfaceCurrentAddressType.setDescription("This object represents the current type of the interface's address on the controller.")
_CLInterfaceCurrentAddress_Type = InetAddress
_CLInterfaceCurrentAddress_Object = MibTableColumn
cLInterfaceCurrentAddress = _CLInterfaceCurrentAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 1, 2, 1, 1, 4),
    _CLInterfaceCurrentAddress_Type()
)
cLInterfaceCurrentAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLInterfaceCurrentAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLInterfaceCurrentAddress.setDescription("This object represents the current address of the interface on the controller.")
_CiscoLwappInterfaceMIBConform_ObjectIdentity = ObjectIdentity
ciscoLwappInterfaceMIBConform = _CiscoLwappInterfaceMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 2)
)
_CiscoLwappInterfaceMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappInterfaceMIBCompliances = _CiscoLwappInterfaceMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 2, 1)
)
_CiscoLwappInterfaceMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLwappInterfaceMIBGroups = _CiscoLwappInterfaceMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 2, 2)
)

# Managed Objects groups

ciscoLwappInterfaceConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 2, 2, 1)
)
ciscoLwappInterfaceConfigGroup.setObjects(
      *(("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceWired"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceQuarantineVlanId"))
)
if mibBuilder.loadTexts:
    ciscoLwappInterfaceConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappInterfaceConfigGroup.setDescription("This collection of objects represent the configuration of interfaces on the controller. ciscoLwappInterfaceConfigGroup object is superseded by ciscoLwappInterfaceConfigGroupRev01.")

ciscoLwappInterfaceGroupConfigSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 2, 2, 2)
)
ciscoLwappInterfaceGroupConfigSup1.setObjects(
      *(("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceGroupDescr"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceGroupIsQuarantine"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceGroupRowStatus"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceGroupMappingRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoLwappInterfaceGroupConfigSup1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappInterfaceGroupConfigSup1.setDescription("This collection of objects represent the configuration of interface groups on the controller. ciscoLwappInterfaceGroupConfigSup1 object is superseded by ciscoLwappInterfaceGroupConfigSup1Rev01.")

ciscoLwappInterfaceConfigGroupRev01 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 2, 2, 3)
)
ciscoLwappInterfaceConfigGroupRev01.setObjects(
      *(("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceWired"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceQuarantineVlanId"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceDhcpOpt82Enabled"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceDhcpProxyMode"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceMdnsProfileName"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceNasId"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceMappingRedPort"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfacePrimaryIPv6AddrType"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfacePrimaryIPv6Addr"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfacePrimaryPrefixLen"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfacePrimaryIPv6GatewayType"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfacePrimaryIPv6Gateway"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceIPv6AclName"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceLinkLocalIDType"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceLinkLocalID"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceIPv6SLAAC"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceLinkSelectEnabled"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceLinkSelectRelaySrcIntf"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceVpnSelectEnabled"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceVpnSelectVpnId"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceVpnselectVrfName"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfacePrimaryIpv6AddrStatus"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceLinkLocalIpv6AddrStatus"))
)
if mibBuilder.loadTexts:
    ciscoLwappInterfaceConfigGroupRev01.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappInterfaceConfigGroupRev01.setDescription("This collection of objects represent the configuration of interfaces on the controller.")

ciscoLwappInterfaceGroupConfigSup1Rev01 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 2, 2, 4)
)
ciscoLwappInterfaceGroupConfigSup1Rev01.setObjects(
      *(("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceGroupDescr"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceGroupIsQuarantine"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceGroupRowStatus"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceGroupMappingRowStatus"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceGroupMdnsProfileName"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceGroupFailDetectMode"))
)
if mibBuilder.loadTexts:
    ciscoLwappInterfaceGroupConfigSup1Rev01.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappInterfaceGroupConfigSup1Rev01.setDescription("This collection of objects represent the configuration of interface groups on the controller.")

ciscoLwappInterfaceInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 2, 2, 5)
)
ciscoLwappInterfaceInfoGroup.setObjects(
      *(("CISCO-LWAPP-INTERFACE-MIB", "cLInterfacePreviousAddressType"),
        ("CISCO-LWAPP-INTERFACE-MIB", "cLInterfacePreviousAddress"),
        ("CISCO-LWAPP-INTERFACE-MIB", "cLInterfaceCurrentAddressType"),
        ("CISCO-LWAPP-INTERFACE-MIB", "cLInterfaceCurrentAddress"))
)
if mibBuilder.loadTexts:
    ciscoLwappInterfaceInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappInterfaceInfoGroup.setDescription("This collection of objects represent the configuration of interface info on the controller.")


# Notification objects

ciscoLwappInterfaceAddressChanged = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 0, 1)
)
ciscoLwappInterfaceAddressChanged.setObjects(
      *(("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceName"),
        ("CISCO-LWAPP-INTERFACE-MIB", "cLInterfacePreviousAddressType"),
        ("CISCO-LWAPP-INTERFACE-MIB", "cLInterfacePreviousAddress"),
        ("CISCO-LWAPP-INTERFACE-MIB", "cLInterfaceCurrentAddressType"),
        ("CISCO-LWAPP-INTERFACE-MIB", "cLInterfaceCurrentAddress"))
)
if mibBuilder.loadTexts:
    ciscoLwappInterfaceAddressChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappInterfaceAddressChanged.setDescription("This notification is generated after the address of an interface is changed.")

ciscoLwappInterfaceIpv6AddressStatus = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 0, 2)
)
ciscoLwappInterfaceIpv6AddressStatus.setObjects(
      *(("CISCO-LWAPP-INTERFACE-MIB", "clInterfaceName"),
        ("CISCO-LWAPP-INTERFACE-MIB", "clInterfacePrimaryIpv6AddrStatus"),
        ("CISCO-LWAPP-INTERFACE-MIB", "cLInterfaceCurrentAddressType"),
        ("CISCO-LWAPP-INTERFACE-MIB", "cLInterfaceCurrentAddress"))
)
if mibBuilder.loadTexts:
    ciscoLwappInterfaceIpv6AddressStatus.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappInterfaceIpv6AddressStatus.setDescription("This notification is generated after the Ipv6 address is changed")


# Notifications groups

ciscoLwappInterfaceNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 2, 2, 6)
)
ciscoLwappInterfaceNotificationGroup.setObjects(
      *(("CISCO-LWAPP-INTERFACE-MIB", "ciscoLwappInterfaceAddressChanged"),
        ("CISCO-LWAPP-INTERFACE-MIB", "ciscoLwappInterfaceIpv6AddressStatus"))
)
if mibBuilder.loadTexts:
    ciscoLwappInterfaceNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappInterfaceNotificationGroup.setDescription("This supplemental collection of objects represents the Interface related notifications sent by the agent to a network management station.")


# Agent capabilities


# Module compliance

ciscoLwappInterfaceMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 2, 1, 1)
)
ciscoLwappInterfaceMIBCompliance.setObjects(
    ("CISCO-LWAPP-INTERFACE-MIB", "ciscoLwappInterfaceConfigGroup")
)
if mibBuilder.loadTexts:
    ciscoLwappInterfaceMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappInterfaceMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappInterfaceMIB module.")

ciscoLwappInterfaceMIBComplianceRev01 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 2, 1, 2)
)
ciscoLwappInterfaceMIBComplianceRev01.setObjects(
      *(("CISCO-LWAPP-INTERFACE-MIB", "ciscoLwappInterfaceConfigGroup"),
        ("CISCO-LWAPP-INTERFACE-MIB", "ciscoLwappInterfaceGroupConfigSup1"))
)
if mibBuilder.loadTexts:
    ciscoLwappInterfaceMIBComplianceRev01.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappInterfaceMIBComplianceRev01.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappInterfaceMIB module.")

ciscoLwappInterfaceMIBComplianceRev02 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 686, 2, 1, 3)
)
ciscoLwappInterfaceMIBComplianceRev02.setObjects(
      *(("CISCO-LWAPP-INTERFACE-MIB", "ciscoLwappInterfaceConfigGroupRev01"),
        ("CISCO-LWAPP-INTERFACE-MIB", "ciscoLwappInterfaceGroupConfigSup1Rev01"),
        ("CISCO-LWAPP-INTERFACE-MIB", "ciscoLwappInterfaceInfoGroup"),
        ("CISCO-LWAPP-INTERFACE-MIB", "ciscoLwappInterfaceNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappInterfaceMIBComplianceRev02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappInterfaceMIBComplianceRev02.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappInterfaceMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-INTERFACE-MIB",
    **{"ciscoLwappInterfaceMIB": ciscoLwappInterfaceMIB,
       "ciscoLwappInterfaceMIBNotifs": ciscoLwappInterfaceMIBNotifs,
       "ciscoLwappInterfaceAddressChanged": ciscoLwappInterfaceAddressChanged,
       "ciscoLwappInterfaceIpv6AddressStatus": ciscoLwappInterfaceIpv6AddressStatus,
       "ciscoLwappInterfaceMIBObjects": ciscoLwappInterfaceMIBObjects,
       "ciscoLwappInterfaceConfig": ciscoLwappInterfaceConfig,
       "clInterfaceConfigTable": clInterfaceConfigTable,
       "clInterfaceConfigEntry": clInterfaceConfigEntry,
       "clInterfaceName": clInterfaceName,
       "clInterfaceWired": clInterfaceWired,
       "clInterfaceQuarantineVlanId": clInterfaceQuarantineVlanId,
       "clInterfaceDhcpOpt82Enabled": clInterfaceDhcpOpt82Enabled,
       "clInterfaceDhcpProxyMode": clInterfaceDhcpProxyMode,
       "clInterfaceMdnsProfileName": clInterfaceMdnsProfileName,
       "clInterfaceNasId": clInterfaceNasId,
       "clInterfaceMappingRedPort": clInterfaceMappingRedPort,
       "clInterfacePrimaryIPv6AddrType": clInterfacePrimaryIPv6AddrType,
       "clInterfacePrimaryIPv6Addr": clInterfacePrimaryIPv6Addr,
       "clInterfacePrimaryPrefixLen": clInterfacePrimaryPrefixLen,
       "clInterfacePrimaryIPv6GatewayType": clInterfacePrimaryIPv6GatewayType,
       "clInterfacePrimaryIPv6Gateway": clInterfacePrimaryIPv6Gateway,
       "clInterfaceIPv6AclName": clInterfaceIPv6AclName,
       "clInterfaceLinkLocalIDType": clInterfaceLinkLocalIDType,
       "clInterfaceLinkLocalID": clInterfaceLinkLocalID,
       "clInterfaceIPv6SLAAC": clInterfaceIPv6SLAAC,
       "clInterfaceLinkSelectEnabled": clInterfaceLinkSelectEnabled,
       "clInterfaceLinkSelectRelaySrcIntf": clInterfaceLinkSelectRelaySrcIntf,
       "clInterfaceVpnSelectEnabled": clInterfaceVpnSelectEnabled,
       "clInterfaceVpnSelectVpnId": clInterfaceVpnSelectVpnId,
       "clInterfaceVpnselectVrfName": clInterfaceVpnselectVrfName,
       "clInterfacePrimaryIpv6AddrStatus": clInterfacePrimaryIpv6AddrStatus,
       "clInterfaceLinkLocalIpv6AddrStatus": clInterfaceLinkLocalIpv6AddrStatus,
       "clInterfaceGroupsConfigTable": clInterfaceGroupsConfigTable,
       "clInterfaceGroupsConfigEntry": clInterfaceGroupsConfigEntry,
       "clInterfaceGroupName": clInterfaceGroupName,
       "clInterfaceGroupDescr": clInterfaceGroupDescr,
       "clInterfaceGroupIsQuarantine": clInterfaceGroupIsQuarantine,
       "clInterfaceGroupRowStatus": clInterfaceGroupRowStatus,
       "clInterfaceGroupMdnsProfileName": clInterfaceGroupMdnsProfileName,
       "clInterfaceGroupFailDetectMode": clInterfaceGroupFailDetectMode,
       "clInterfaceGroupsMappingTable": clInterfaceGroupsMappingTable,
       "clInterfaceGroupsMappingEntry": clInterfaceGroupsMappingEntry,
       "clInterfaceGroupMappingRowStatus": clInterfaceGroupMappingRowStatus,
       "ciscoLwappInterfaceInfo": ciscoLwappInterfaceInfo,
       "cLInterfaceTable": cLInterfaceTable,
       "cLInterfaceEntry": cLInterfaceEntry,
       "cLInterfacePreviousAddressType": cLInterfacePreviousAddressType,
       "cLInterfacePreviousAddress": cLInterfacePreviousAddress,
       "cLInterfaceCurrentAddressType": cLInterfaceCurrentAddressType,
       "cLInterfaceCurrentAddress": cLInterfaceCurrentAddress,
       "ciscoLwappInterfaceMIBConform": ciscoLwappInterfaceMIBConform,
       "ciscoLwappInterfaceMIBCompliances": ciscoLwappInterfaceMIBCompliances,
       "ciscoLwappInterfaceMIBCompliance": ciscoLwappInterfaceMIBCompliance,
       "ciscoLwappInterfaceMIBComplianceRev01": ciscoLwappInterfaceMIBComplianceRev01,
       "ciscoLwappInterfaceMIBComplianceRev02": ciscoLwappInterfaceMIBComplianceRev02,
       "ciscoLwappInterfaceMIBGroups": ciscoLwappInterfaceMIBGroups,
       "ciscoLwappInterfaceConfigGroup": ciscoLwappInterfaceConfigGroup,
       "ciscoLwappInterfaceGroupConfigSup1": ciscoLwappInterfaceGroupConfigSup1,
       "ciscoLwappInterfaceConfigGroupRev01": ciscoLwappInterfaceConfigGroupRev01,
       "ciscoLwappInterfaceGroupConfigSup1Rev01": ciscoLwappInterfaceGroupConfigSup1Rev01,
       "ciscoLwappInterfaceInfoGroup": ciscoLwappInterfaceInfoGroup,
       "ciscoLwappInterfaceNotificationGroup": ciscoLwappInterfaceNotificationGroup}
)
