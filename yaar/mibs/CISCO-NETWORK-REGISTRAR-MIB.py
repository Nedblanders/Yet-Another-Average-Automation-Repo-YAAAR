# SNMP MIB module (CISCO-NETWORK-REGISTRAR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-NETWORK-REGISTRAR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:53:31 2026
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

(InetAddressIPv6,) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressIPv6")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoNetworkRegistrarMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 120)
)
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarMIB.setRevisions(
        ("2023-01-22 00:00",
         "2017-04-03 00:00",
         "2016-09-23 00:00",
         "2014-06-13 00:00",
         "2013-05-24 00:00",
         "2010-05-24 00:00",
         "2005-03-03 00:00",
         "2003-01-11 00:00",
         "1999-06-17 00:00",
         "1998-11-01 00:00")
    )
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarMIB.setLastUpdated("202301220000Z")
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cnr-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarMIB.setDescription("MIB for Cisco Network Registrar (CNR).")


# Types definitions


# TEXTUAL-CONVENTIONS



class CnrPhysAddress(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 18),
    )

    if mibBuilder.loadTexts:
        description = "A Layer 1 address which includes the hardware address space as well as the usual MAC address. This object is encoded as a sequence of octets: 1st octet is the type (RFC 2131 htype field) 2nd octet is the hardware address length (RFC 2131 hlen field) 3rd and later octets are the hardware address (RFC 2131 chaddr field) This encoding is intended to mirror the representation of MAC addresses in DHCP."
    if mibBuilder.loadTexts:
        reference = "RFC 2131"


# MIB Managed Objects in the order of their OIDs

_CiscoNetworkRegistrarMIBObjects_ObjectIdentity = ObjectIdentity
ciscoNetworkRegistrarMIBObjects = _CiscoNetworkRegistrarMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1)
)
_CnrDHCP_ObjectIdentity = ObjectIdentity
cnrDHCP = _CnrDHCP_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 1)
)
_CnrDHCPScopeTable_Object = MibTable
cnrDHCPScopeTable = _CnrDHCPScopeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cnrDHCPScopeTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cnrDHCPScopeTable.setDescription("The table listing characteristics of all scopes. Entries in this table correspond to scopes, which are added and deleted via the CNR GUI or CLI.")
_CnrDHCPScopeEntry_Object = MibTableRow
cnrDHCPScopeEntry = _CnrDHCPScopeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 1, 1, 1)
)
cnrDHCPScopeEntry.setIndexNames(
    (0, "CISCO-NETWORK-REGISTRAR-MIB", "cnrDHCPScopeName"),
)
if mibBuilder.loadTexts:
    cnrDHCPScopeEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cnrDHCPScopeEntry.setDescription("An entry in the cnrDHCPScopeTable.")


class _CnrDHCPScopeName_Type(DisplayString):
    """Custom type cnrDHCPScopeName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )


_CnrDHCPScopeName_Type.__name__ = "DisplayString"
_CnrDHCPScopeName_Object = MibTableColumn
cnrDHCPScopeName = _CnrDHCPScopeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 1, 1, 1, 1),
    _CnrDHCPScopeName_Type()
)
cnrDHCPScopeName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnrDHCPScopeName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cnrDHCPScopeName.setDescription("The name of the scope, which uniquely identifies an entry in the cnrDHCPScopeTable.")
_CnrDHCPScopeFreeAddrLowThreshold_Type = Unsigned32
_CnrDHCPScopeFreeAddrLowThreshold_Object = MibTableColumn
cnrDHCPScopeFreeAddrLowThreshold = _CnrDHCPScopeFreeAddrLowThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 1, 1, 1, 2),
    _CnrDHCPScopeFreeAddrLowThreshold_Type()
)
cnrDHCPScopeFreeAddrLowThreshold.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrDHCPScopeFreeAddrLowThreshold.setStatus("deprecated")
if mibBuilder.loadTexts:
    cnrDHCPScopeFreeAddrLowThreshold.setDescription("The low threshold for available free addresses in this scope. If the value for available free addresses in this scope becomes equal to or less than this value, a cnrDHCPScopeFreeAddrLowThreshold event is generated for this scope. No more cnrDHCPScopeFreeAddrLowThreshold events will be generated for this scope during this execution of the DHCP server until the value for available free addresses has exceeded the value of cnrDHCPScopeFreeAddrHighThreshold. This value may be expressed as either an absolute value or a percentage; the units are specified by the value of cnrDHCPScopeFreeAddrUnits.")
_CnrDHCPScopeFreeAddrHighThreshold_Type = Unsigned32
_CnrDHCPScopeFreeAddrHighThreshold_Object = MibTableColumn
cnrDHCPScopeFreeAddrHighThreshold = _CnrDHCPScopeFreeAddrHighThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 1, 1, 1, 3),
    _CnrDHCPScopeFreeAddrHighThreshold_Type()
)
cnrDHCPScopeFreeAddrHighThreshold.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrDHCPScopeFreeAddrHighThreshold.setStatus("deprecated")
if mibBuilder.loadTexts:
    cnrDHCPScopeFreeAddrHighThreshold.setDescription("The high threshold for available free addresses in this scope. If a cnrDHCPScopeFreeAddrLowThreshold event has been generated for this scope, and the value for available free addresses has exceeded the value of cnrDHCPScopeFreeAddrHighThreshold, then a ciscoNetRegFreeAddressHigh event will be generated. No more ciscoNetRegFreeAddressHigh events will be generated for this scope during this execution of the DHCP server until the value for available free addresses becomes equal to or less than the value of cnrDHCPScopeFreeAddrHighThreshold. This value may be expressed as either an absolute value or a percentage; the units are specified by the value of cnrDHCPScopeFreeAddrUnits.")
_CnrDHCPScopeFreeAddrValue_Type = Unsigned32
_CnrDHCPScopeFreeAddrValue_Object = MibTableColumn
cnrDHCPScopeFreeAddrValue = _CnrDHCPScopeFreeAddrValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 1, 1, 1, 4),
    _CnrDHCPScopeFreeAddrValue_Type()
)
cnrDHCPScopeFreeAddrValue.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrDHCPScopeFreeAddrValue.setStatus("deprecated")
if mibBuilder.loadTexts:
    cnrDHCPScopeFreeAddrValue.setDescription("The number of IP addresses which are available within this scope. May be expressed as either an absolute value or a percentage; the units are given by the value of cnrDHCPScopeFreeAddrUnits.")


class _CnrDHCPScopeFreeAddrUnits_Type(Integer32):
    """Custom type cnrDHCPScopeFreeAddrUnits based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("value", 1),
          ("percent", 2))
    )


_CnrDHCPScopeFreeAddrUnits_Type.__name__ = "Integer32"
_CnrDHCPScopeFreeAddrUnits_Object = MibTableColumn
cnrDHCPScopeFreeAddrUnits = _CnrDHCPScopeFreeAddrUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 1, 1, 1, 5),
    _CnrDHCPScopeFreeAddrUnits_Type()
)
cnrDHCPScopeFreeAddrUnits.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrDHCPScopeFreeAddrUnits.setStatus("deprecated")
if mibBuilder.loadTexts:
    cnrDHCPScopeFreeAddrUnits.setDescription("The units associated with the value of cnrDHCPScopeFreeAddrValue.")
_CnrNotifObjects_ObjectIdentity = ObjectIdentity
cnrNotifObjects = _CnrNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2)
)
_CnrNotifDupIpAddress_Type = IpAddress
_CnrNotifDupIpAddress_Object = MibScalar
cnrNotifDupIpAddress = _CnrNotifDupIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 1),
    _CnrNotifDupIpAddress_Type()
)
cnrNotifDupIpAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifDupIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifDupIpAddress.setDescription("The IP address which was found to be a duplicate.")
_CnrNotifMACAddress_Type = CnrPhysAddress
_CnrNotifMACAddress_Object = MibScalar
cnrNotifMACAddress = _CnrNotifMACAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 2),
    _CnrNotifMACAddress_Type()
)
cnrNotifMACAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifMACAddress.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifMACAddress.setDescription("The offending MAC address which caused a duplicate IP address to be detected.")
_CnrNotifServer_Type = IpAddress
_CnrNotifServer_Object = MibScalar
cnrNotifServer = _CnrNotifServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 3),
    _CnrNotifServer_Type()
)
cnrNotifServer.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifServer.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifServer.setDescription("The IP Address of a server with which CNR is attempting to communicate.")


class _CnrNotifServerType_Type(Integer32):
    """Custom type cnrNotifServerType based on Integer32"""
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
        *(("dns", 1),
          ("dhcp", 2),
          ("ldap", 3),
          ("tftp", 4),
          ("ccm", 5))
    )


_CnrNotifServerType_Type.__name__ = "Integer32"
_CnrNotifServerType_Object = MibScalar
cnrNotifServerType = _CnrNotifServerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 4),
    _CnrNotifServerType_Type()
)
cnrNotifServerType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifServerType.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifServerType.setDescription("The type of server.")


class _CnrNotifDupIpAddressDetectedBy_Type(Integer32):
    """Custom type cnrNotifDupIpAddressDetectedBy based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dhcpClient", 1),
          ("dhcpServer", 2))
    )


_CnrNotifDupIpAddressDetectedBy_Type.__name__ = "Integer32"
_CnrNotifDupIpAddressDetectedBy_Object = MibScalar
cnrNotifDupIpAddressDetectedBy = _CnrNotifDupIpAddressDetectedBy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 5),
    _CnrNotifDupIpAddressDetectedBy_Type()
)
cnrNotifDupIpAddressDetectedBy.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifDupIpAddressDetectedBy.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifDupIpAddressDetectedBy.setDescription("For a ciscoNetRegDuplicateAddress notification, this object indicates whether the client or server detected the condition.")
_CnrNotifContestedIpAddress_Type = IpAddress
_CnrNotifContestedIpAddress_Object = MibScalar
cnrNotifContestedIpAddress = _CnrNotifContestedIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 6),
    _CnrNotifContestedIpAddress_Type()
)
cnrNotifContestedIpAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifContestedIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifContestedIpAddress.setDescription("The IP address for which ownership is claimed by two or more DHCP servers.")
_CnrNotifDHCPScopeFreeAddrLow_Type = Unsigned32
_CnrNotifDHCPScopeFreeAddrLow_Object = MibScalar
cnrNotifDHCPScopeFreeAddrLow = _CnrNotifDHCPScopeFreeAddrLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 7),
    _CnrNotifDHCPScopeFreeAddrLow_Type()
)
cnrNotifDHCPScopeFreeAddrLow.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifDHCPScopeFreeAddrLow.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifDHCPScopeFreeAddrLow.setUnits("percentage")
if mibBuilder.loadTexts:
    cnrNotifDHCPScopeFreeAddrLow.setDescription("This object is used to determine the start of the address shortage condition. When the number of free addresses is equal to or less than the value contained by this object the ciscoNetRegFreeAddrLowThreshold notification will be generated. The low address condition will continue until the number of free addresses has reached or exceeded the number specified by the cnrNotifDHCPScopeFreeAddrHigh object. The ciscoNetRegFreeAddrLowThreshold notification will only be generated when the low address condition is first encountered. These thresholds objects and notifications apply to scopes defined for the DHCP server. The cnrDHCPScope object indicates to which scope these objects and notifications are to be applied.")
_CnrNotifDHCPScopeFreeAddrHigh_Type = Unsigned32
_CnrNotifDHCPScopeFreeAddrHigh_Object = MibScalar
cnrNotifDHCPScopeFreeAddrHigh = _CnrNotifDHCPScopeFreeAddrHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 8),
    _CnrNotifDHCPScopeFreeAddrHigh_Type()
)
cnrNotifDHCPScopeFreeAddrHigh.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifDHCPScopeFreeAddrHigh.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifDHCPScopeFreeAddrHigh.setUnits("percentage")
if mibBuilder.loadTexts:
    cnrNotifDHCPScopeFreeAddrHigh.setDescription("This object is used to determine the end of address shortage. When the number of free addresses is equal to or greater than the value contained by this object the ciscoNetRegFreeAddrHighThreshold notification will be generated. The ciscoNetRegFreeAddrHighThreshold notification will only be generated when the first time the cnrNotifDHCPScopeFreeAddrHigh is exceeded. These thresholds objects and notifications apply to scopes defined for the DHCP server. The cnrDHCPScope object indicates to which scope these objects and notifications are to be applied.")
_CnrNotifDHCPScopeFreeAddrValue_Type = Gauge32
_CnrNotifDHCPScopeFreeAddrValue_Object = MibScalar
cnrNotifDHCPScopeFreeAddrValue = _CnrNotifDHCPScopeFreeAddrValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 9),
    _CnrNotifDHCPScopeFreeAddrValue_Type()
)
cnrNotifDHCPScopeFreeAddrValue.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifDHCPScopeFreeAddrValue.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifDHCPScopeFreeAddrValue.setUnits("IP addresses")
if mibBuilder.loadTexts:
    cnrNotifDHCPScopeFreeAddrValue.setDescription("The number of IP addresses which are available within the scope specified by the cnrDHCPScope object.")


class _CnrNotifDHCPThresholdType_Type(Integer32):
    """Custom type cnrNotifDHCPThresholdType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("scope", 1),
          ("network", 2),
          ("selectionTags", 3))
    )


_CnrNotifDHCPThresholdType_Type.__name__ = "Integer32"
_CnrNotifDHCPThresholdType_Object = MibScalar
cnrNotifDHCPThresholdType = _CnrNotifDHCPThresholdType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 10),
    _CnrNotifDHCPThresholdType_Type()
)
cnrNotifDHCPThresholdType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifDHCPThresholdType.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifDHCPThresholdType.setDescription("The type of threshold that is causing the notification. Threshold is configured based on the following types: Type Threshold Configuration ---- ----------------------- scope level of single scope network level of an entire group of scopes sharing the same primary subnet selectionTags level of a group of scopes sharing the same primary subnet and selection tags.")


class _CnrNotifDHCPThresholdValue_Type(DisplayString):
    """Custom type cnrNotifDHCPThresholdValue based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )


_CnrNotifDHCPThresholdValue_Type.__name__ = "DisplayString"
_CnrNotifDHCPThresholdValue_Object = MibScalar
cnrNotifDHCPThresholdValue = _CnrNotifDHCPThresholdValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 11),
    _CnrNotifDHCPThresholdValue_Type()
)
cnrNotifDHCPThresholdValue.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifDHCPThresholdValue.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifDHCPThresholdValue.setDescription("The value of the type of threshold that is causing the notification. Type Value ---- ----- scope primary or secondary subnet number network scope's primary or secondary subnet number selectionTags selection tag list.")


class _CnrNotifDHCPScopeName_Type(DisplayString):
    """Custom type cnrNotifDHCPScopeName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )


_CnrNotifDHCPScopeName_Type.__name__ = "DisplayString"
_CnrNotifDHCPScopeName_Object = MibScalar
cnrNotifDHCPScopeName = _CnrNotifDHCPScopeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 12),
    _CnrNotifDHCPScopeName_Type()
)
cnrNotifDHCPScopeName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifDHCPScopeName.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifDHCPScopeName.setDescription("The name of the DHCP scope.")
_CnrNotifPrimarySubnetNumber_Type = DisplayString
_CnrNotifPrimarySubnetNumber_Object = MibScalar
cnrNotifPrimarySubnetNumber = _CnrNotifPrimarySubnetNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 13),
    _CnrNotifPrimarySubnetNumber_Type()
)
cnrNotifPrimarySubnetNumber.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifPrimarySubnetNumber.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifPrimarySubnetNumber.setDescription("The primary subnet number of the network interface of which the scope is part.")


class _CnrNotifRelatedServerType_Type(Integer32):
    """Custom type cnrNotifRelatedServerType based on Integer32"""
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
        *(("dnsPrimary", 1),
          ("ldap", 2),
          ("failoverPartner", 3),
          ("relay-agent", 4))
    )


_CnrNotifRelatedServerType_Type.__name__ = "Integer32"
_CnrNotifRelatedServerType_Object = MibScalar
cnrNotifRelatedServerType = _CnrNotifRelatedServerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 14),
    _CnrNotifRelatedServerType_Type()
)
cnrNotifRelatedServerType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifRelatedServerType.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifRelatedServerType.setDescription("The type of related server.")
_CnrNotifDnsServerIpAddress_Type = IpAddress
_CnrNotifDnsServerIpAddress_Object = MibScalar
cnrNotifDnsServerIpAddress = _CnrNotifDnsServerIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 15),
    _CnrNotifDnsServerIpAddress_Type()
)
cnrNotifDnsServerIpAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifDnsServerIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifDnsServerIpAddress.setDescription("The IP address of the DNS server.")
_CnrNotifZoneName_Type = DisplayString
_CnrNotifZoneName_Object = MibScalar
cnrNotifZoneName = _CnrNotifZoneName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 16),
    _CnrNotifZoneName_Type()
)
cnrNotifZoneName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifZoneName.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifZoneName.setDescription("The name of the zone.")


class _CnrNotifDnsRemoteServersList_Type(DisplayString):
    """Custom type cnrNotifDnsRemoteServersList based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 254),
    )


_CnrNotifDnsRemoteServersList_Type.__name__ = "DisplayString"
_CnrNotifDnsRemoteServersList_Object = MibScalar
cnrNotifDnsRemoteServersList = _CnrNotifDnsRemoteServersList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 17),
    _CnrNotifDnsRemoteServersList_Type()
)
cnrNotifDnsRemoteServersList.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifDnsRemoteServersList.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifDnsRemoteServersList.setDescription("Comma-separated list of remote server IP addresses.")
_CnrNotifIPv6Server_Type = InetAddressIPv6
_CnrNotifIPv6Server_Object = MibScalar
cnrNotifIPv6Server = _CnrNotifIPv6Server_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 18),
    _CnrNotifIPv6Server_Type()
)
cnrNotifIPv6Server.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifIPv6Server.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifIPv6Server.setDescription("The IPv6 Address of a server with which CNR is attempting to communicate.")


class _CnrNotifFailoverPairName_Type(SnmpAdminString):
    """Custom type cnrNotifFailoverPairName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CnrNotifFailoverPairName_Type.__name__ = "SnmpAdminString"
_CnrNotifFailoverPairName_Object = MibScalar
cnrNotifFailoverPairName = _CnrNotifFailoverPairName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 19),
    _CnrNotifFailoverPairName_Type()
)
cnrNotifFailoverPairName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifFailoverPairName.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifFailoverPairName.setDescription("The name of the failover-pair.")


class _CnrNotifFailoverCfgErrType_Type(Integer32):
    """Custom type cnrNotifFailoverCfgErrType based on Integer32"""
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
        *(("mclt-error", 1),
          ("hba-error", 2),
          ("backup-percentage-error", 3),
          ("server-address-error", 4),
          ("config-error", 5),
          ("internal-error", 6),
          ("backup-load-balancing-config-error", 7),
          ("main-load-balancing-config-error", 8))
    )


_CnrNotifFailoverCfgErrType_Type.__name__ = "Integer32"
_CnrNotifFailoverCfgErrType_Object = MibScalar
cnrNotifFailoverCfgErrType = _CnrNotifFailoverCfgErrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 20),
    _CnrNotifFailoverCfgErrType_Type()
)
cnrNotifFailoverCfgErrType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifFailoverCfgErrType.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifFailoverCfgErrType.setDescription("The failover configuration error type.")
_CnrNotifDnsServerIp6Address_Type = InetAddressIPv6
_CnrNotifDnsServerIp6Address_Object = MibScalar
cnrNotifDnsServerIp6Address = _CnrNotifDnsServerIp6Address_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 21),
    _CnrNotifDnsServerIp6Address_Type()
)
cnrNotifDnsServerIp6Address.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifDnsServerIp6Address.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifDnsServerIp6Address.setDescription("The IPv6 address of the DNS server.")
_CnrNotifMainIPAddress_Type = IpAddress
_CnrNotifMainIPAddress_Object = MibScalar
cnrNotifMainIPAddress = _CnrNotifMainIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 22),
    _CnrNotifMainIPAddress_Type()
)
cnrNotifMainIPAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifMainIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifMainIPAddress.setDescription("The IP address of the main server.")
_CnrNotifMainIPv6Address_Type = InetAddressIPv6
_CnrNotifMainIPv6Address_Object = MibScalar
cnrNotifMainIPv6Address = _CnrNotifMainIPv6Address_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 23),
    _CnrNotifMainIPv6Address_Type()
)
cnrNotifMainIPv6Address.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifMainIPv6Address.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifMainIPv6Address.setDescription("The IPv6 address of the main server.")
_CnrNotifBackupIPAddress_Type = IpAddress
_CnrNotifBackupIPAddress_Object = MibScalar
cnrNotifBackupIPAddress = _CnrNotifBackupIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 24),
    _CnrNotifBackupIPAddress_Type()
)
cnrNotifBackupIPAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifBackupIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifBackupIPAddress.setDescription("The IP address of the backup server.")
_CnrNotifBackupIPv6Address_Type = InetAddressIPv6
_CnrNotifBackupIPv6Address_Object = MibScalar
cnrNotifBackupIPv6Address = _CnrNotifBackupIPv6Address_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 25),
    _CnrNotifBackupIPv6Address_Type()
)
cnrNotifBackupIPv6Address.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifBackupIPv6Address.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifBackupIPv6Address.setDescription("The IPv6 address of the backup server.")


class _CnrNotifSyncDirection_Type(Integer32):
    """Custom type cnrNotifSyncDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("main-to-backup", 1),
          ("backup-to-main", 2))
    )


_CnrNotifSyncDirection_Type.__name__ = "Integer32"
_CnrNotifSyncDirection_Object = MibScalar
cnrNotifSyncDirection = _CnrNotifSyncDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 26),
    _CnrNotifSyncDirection_Type()
)
cnrNotifSyncDirection.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifSyncDirection.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifSyncDirection.setDescription("Direction of the failover sync operation.")


class _CnrNotifSyncError_Type(SnmpAdminString):
    """Custom type cnrNotifSyncError based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CnrNotifSyncError_Type.__name__ = "SnmpAdminString"
_CnrNotifSyncError_Object = MibScalar
cnrNotifSyncError = _CnrNotifSyncError_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 2, 27),
    _CnrNotifSyncError_Type()
)
cnrNotifSyncError.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cnrNotifSyncError.setStatus("current")
if mibBuilder.loadTexts:
    cnrNotifSyncError.setDescription("Error observed during failover sync operation.")
_CnrNotifCfgObjects_ObjectIdentity = ObjectIdentity
cnrNotifCfgObjects = _CnrNotifCfgObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3)
)


class _CnrEnableFreeAddressLow_Type(TruthValue):
    """Custom type cnrEnableFreeAddressLow based on TruthValue"""
    defaultValue = 2


_CnrEnableFreeAddressLow_Type.__name__ = "TruthValue"
_CnrEnableFreeAddressLow_Object = MibScalar
cnrEnableFreeAddressLow = _CnrEnableFreeAddressLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 1),
    _CnrEnableFreeAddressLow_Type()
)
cnrEnableFreeAddressLow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableFreeAddressLow.setStatus("deprecated")
if mibBuilder.loadTexts:
    cnrEnableFreeAddressLow.setDescription("Indicates whether the ciscoNetRegFreeAddressLow notification should be generated for this entity.")


class _CnrEnableFreeAddressHigh_Type(TruthValue):
    """Custom type cnrEnableFreeAddressHigh based on TruthValue"""
    defaultValue = 2


_CnrEnableFreeAddressHigh_Type.__name__ = "TruthValue"
_CnrEnableFreeAddressHigh_Object = MibScalar
cnrEnableFreeAddressHigh = _CnrEnableFreeAddressHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 2),
    _CnrEnableFreeAddressHigh_Type()
)
cnrEnableFreeAddressHigh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableFreeAddressHigh.setStatus("deprecated")
if mibBuilder.loadTexts:
    cnrEnableFreeAddressHigh.setDescription("Indicates whether the ciscoNetRegFreeAddressHigh notification should be generated for this entity.")


class _CnrEnableServerStart_Type(TruthValue):
    """Custom type cnrEnableServerStart based on TruthValue"""
    defaultValue = 2


_CnrEnableServerStart_Type.__name__ = "TruthValue"
_CnrEnableServerStart_Object = MibScalar
cnrEnableServerStart = _CnrEnableServerStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 3),
    _CnrEnableServerStart_Type()
)
cnrEnableServerStart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableServerStart.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableServerStart.setDescription("Indicates whether the ciscoNetRegServerStart notification should be generated for this entity.")


class _CnrEnableServerStop_Type(TruthValue):
    """Custom type cnrEnableServerStop based on TruthValue"""
    defaultValue = 2


_CnrEnableServerStop_Type.__name__ = "TruthValue"
_CnrEnableServerStop_Object = MibScalar
cnrEnableServerStop = _CnrEnableServerStop_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 4),
    _CnrEnableServerStop_Type()
)
cnrEnableServerStop.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableServerStop.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableServerStop.setDescription("Indicates whether the ciscoNetRegServerStop notification should be generated for this entity.")


class _CnrEnableDNSQueueTooBig_Type(TruthValue):
    """Custom type cnrEnableDNSQueueTooBig based on TruthValue"""
    defaultValue = 2


_CnrEnableDNSQueueTooBig_Type.__name__ = "TruthValue"
_CnrEnableDNSQueueTooBig_Object = MibScalar
cnrEnableDNSQueueTooBig = _CnrEnableDNSQueueTooBig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 5),
    _CnrEnableDNSQueueTooBig_Type()
)
cnrEnableDNSQueueTooBig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableDNSQueueTooBig.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableDNSQueueTooBig.setDescription("Indicates whether the ciscoNetRegDNSQueueTooBig notification should be generated for this entity.")


class _CnrEnableOtherServerNotResponding_Type(TruthValue):
    """Custom type cnrEnableOtherServerNotResponding based on TruthValue"""
    defaultValue = 2


_CnrEnableOtherServerNotResponding_Type.__name__ = "TruthValue"
_CnrEnableOtherServerNotResponding_Object = MibScalar
cnrEnableOtherServerNotResponding = _CnrEnableOtherServerNotResponding_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 6),
    _CnrEnableOtherServerNotResponding_Type()
)
cnrEnableOtherServerNotResponding.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableOtherServerNotResponding.setStatus("deprecated")
if mibBuilder.loadTexts:
    cnrEnableOtherServerNotResponding.setDescription("Indicates whether the ciscoNetRegOtherServerNotResponding notification should be generated for this entity.")


class _CnrEnableDuplicateAddress_Type(TruthValue):
    """Custom type cnrEnableDuplicateAddress based on TruthValue"""
    defaultValue = 2


_CnrEnableDuplicateAddress_Type.__name__ = "TruthValue"
_CnrEnableDuplicateAddress_Object = MibScalar
cnrEnableDuplicateAddress = _CnrEnableDuplicateAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 7),
    _CnrEnableDuplicateAddress_Type()
)
cnrEnableDuplicateAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableDuplicateAddress.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableDuplicateAddress.setDescription("Indicates whether the ciscoNetRegDuplicateAddress notification should be generated for this entity.")


class _CnrEnableAddressConflict_Type(TruthValue):
    """Custom type cnrEnableAddressConflict based on TruthValue"""
    defaultValue = 2


_CnrEnableAddressConflict_Type.__name__ = "TruthValue"
_CnrEnableAddressConflict_Object = MibScalar
cnrEnableAddressConflict = _CnrEnableAddressConflict_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 8),
    _CnrEnableAddressConflict_Type()
)
cnrEnableAddressConflict.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableAddressConflict.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableAddressConflict.setDescription("Indicates whether the ciscoNetRegAddressConflict notification should be generated for this entity.")


class _CnrEnableOtherServerResponding_Type(TruthValue):
    """Custom type cnrEnableOtherServerResponding based on TruthValue"""
    defaultValue = 2


_CnrEnableOtherServerResponding_Type.__name__ = "TruthValue"
_CnrEnableOtherServerResponding_Object = MibScalar
cnrEnableOtherServerResponding = _CnrEnableOtherServerResponding_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 9),
    _CnrEnableOtherServerResponding_Type()
)
cnrEnableOtherServerResponding.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableOtherServerResponding.setStatus("deprecated")
if mibBuilder.loadTexts:
    cnrEnableOtherServerResponding.setDescription("Indicates whether the ciscoNetRegOtherServerResponding notification should be generated for this entity.")


class _CnrEnableFailoverConfigMismatch_Type(TruthValue):
    """Custom type cnrEnableFailoverConfigMismatch based on TruthValue"""
    defaultValue = 2


_CnrEnableFailoverConfigMismatch_Type.__name__ = "TruthValue"
_CnrEnableFailoverConfigMismatch_Object = MibScalar
cnrEnableFailoverConfigMismatch = _CnrEnableFailoverConfigMismatch_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 10),
    _CnrEnableFailoverConfigMismatch_Type()
)
cnrEnableFailoverConfigMismatch.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableFailoverConfigMismatch.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableFailoverConfigMismatch.setDescription("Indicates whether the ciscoNetRegFailoverConfigMismatch notification should be generated for this entity.")


class _CnrEnableFreeAddrLow_Type(TruthValue):
    """Custom type cnrEnableFreeAddrLow based on TruthValue"""
    defaultValue = 2


_CnrEnableFreeAddrLow_Type.__name__ = "TruthValue"
_CnrEnableFreeAddrLow_Object = MibScalar
cnrEnableFreeAddrLow = _CnrEnableFreeAddrLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 11),
    _CnrEnableFreeAddrLow_Type()
)
cnrEnableFreeAddrLow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableFreeAddrLow.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableFreeAddrLow.setDescription("Indicates whether the ciscoNetRegFreeAddrLowThreshold notification should be generated for this entity.")


class _CnrEnableFreeAddrHigh_Type(TruthValue):
    """Custom type cnrEnableFreeAddrHigh based on TruthValue"""
    defaultValue = 2


_CnrEnableFreeAddrHigh_Type.__name__ = "TruthValue"
_CnrEnableFreeAddrHigh_Object = MibScalar
cnrEnableFreeAddrHigh = _CnrEnableFreeAddrHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 12),
    _CnrEnableFreeAddrHigh_Type()
)
cnrEnableFreeAddrHigh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableFreeAddrHigh.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableFreeAddrHigh.setDescription("Indicates whether the ciscoNetRegFreeAddrHighThreshold notification should be generated for this entity.")


class _CnrEnableOtherServerNotResp_Type(TruthValue):
    """Custom type cnrEnableOtherServerNotResp based on TruthValue"""
    defaultValue = 2


_CnrEnableOtherServerNotResp_Type.__name__ = "TruthValue"
_CnrEnableOtherServerNotResp_Object = MibScalar
cnrEnableOtherServerNotResp = _CnrEnableOtherServerNotResp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 13),
    _CnrEnableOtherServerNotResp_Type()
)
cnrEnableOtherServerNotResp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableOtherServerNotResp.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableOtherServerNotResp.setDescription("Indicates whether the ciscoNetRegOtherServerNotResp notification should be generated for this entity.")


class _CnrEnableOtherServerResp_Type(TruthValue):
    """Custom type cnrEnableOtherServerResp based on TruthValue"""
    defaultValue = 2


_CnrEnableOtherServerResp_Type.__name__ = "TruthValue"
_CnrEnableOtherServerResp_Object = MibScalar
cnrEnableOtherServerResp = _CnrEnableOtherServerResp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 14),
    _CnrEnableOtherServerResp_Type()
)
cnrEnableOtherServerResp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableOtherServerResp.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableOtherServerResp.setDescription("Indicates whether the ciscoNetRegOtherServerResp notification should be generated for this entity.")


class _CnrEnableHaDnsPartnerDown_Type(TruthValue):
    """Custom type cnrEnableHaDnsPartnerDown based on TruthValue"""
    defaultValue = 2


_CnrEnableHaDnsPartnerDown_Type.__name__ = "TruthValue"
_CnrEnableHaDnsPartnerDown_Object = MibScalar
cnrEnableHaDnsPartnerDown = _CnrEnableHaDnsPartnerDown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 15),
    _CnrEnableHaDnsPartnerDown_Type()
)
cnrEnableHaDnsPartnerDown.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableHaDnsPartnerDown.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableHaDnsPartnerDown.setDescription("Indicates whether the ciscoNetRegHaDnsPartnerDown notification should be generated for this entity. ")


class _CnrEnableHaDnsPartnerUp_Type(TruthValue):
    """Custom type cnrEnableHaDnsPartnerUp based on TruthValue"""
    defaultValue = 2


_CnrEnableHaDnsPartnerUp_Type.__name__ = "TruthValue"
_CnrEnableHaDnsPartnerUp_Object = MibScalar
cnrEnableHaDnsPartnerUp = _CnrEnableHaDnsPartnerUp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 16),
    _CnrEnableHaDnsPartnerUp_Type()
)
cnrEnableHaDnsPartnerUp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableHaDnsPartnerUp.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableHaDnsPartnerUp.setDescription("Indicates whether the ciscoNetRegHaDnsPartnerUp notification should be generated for this entity.")


class _CnrEnableMastersNotResp_Type(TruthValue):
    """Custom type cnrEnableMastersNotResp based on TruthValue"""
    defaultValue = 2


_CnrEnableMastersNotResp_Type.__name__ = "TruthValue"
_CnrEnableMastersNotResp_Object = MibScalar
cnrEnableMastersNotResp = _CnrEnableMastersNotResp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 17),
    _CnrEnableMastersNotResp_Type()
)
cnrEnableMastersNotResp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableMastersNotResp.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableMastersNotResp.setDescription("Indicates whether the ciscoNetRegMastersNotResp notification should be generated for this entity.")


class _CnrEnableMastersResp_Type(TruthValue):
    """Custom type cnrEnableMastersResp based on TruthValue"""
    defaultValue = 2


_CnrEnableMastersResp_Type.__name__ = "TruthValue"
_CnrEnableMastersResp_Object = MibScalar
cnrEnableMastersResp = _CnrEnableMastersResp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 18),
    _CnrEnableMastersResp_Type()
)
cnrEnableMastersResp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableMastersResp.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableMastersResp.setDescription("Indicates whether the ciscoNetRegMastersResp notification should be generated for this entity.")


class _CnrEnableSecondaryZoneExpired_Type(TruthValue):
    """Custom type cnrEnableSecondaryZoneExpired based on TruthValue"""
    defaultValue = 2


_CnrEnableSecondaryZoneExpired_Type.__name__ = "TruthValue"
_CnrEnableSecondaryZoneExpired_Object = MibScalar
cnrEnableSecondaryZoneExpired = _CnrEnableSecondaryZoneExpired_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 19),
    _CnrEnableSecondaryZoneExpired_Type()
)
cnrEnableSecondaryZoneExpired.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableSecondaryZoneExpired.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableSecondaryZoneExpired.setDescription("Indicates whether the ciscoNetRegSecondaryZonesExpired notification should be generated for this entity.")


class _CnrEnableDnsForwardersNotResp_Type(TruthValue):
    """Custom type cnrEnableDnsForwardersNotResp based on TruthValue"""
    defaultValue = 2


_CnrEnableDnsForwardersNotResp_Type.__name__ = "TruthValue"
_CnrEnableDnsForwardersNotResp_Object = MibScalar
cnrEnableDnsForwardersNotResp = _CnrEnableDnsForwardersNotResp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 20),
    _CnrEnableDnsForwardersNotResp_Type()
)
cnrEnableDnsForwardersNotResp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableDnsForwardersNotResp.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableDnsForwardersNotResp.setDescription("Indicates whether the ciscoNetRegDnsForwardersNotResp notification should be generated for this entity.")


class _CnrEnableDnsForwardersResp_Type(TruthValue):
    """Custom type cnrEnableDnsForwardersResp based on TruthValue"""
    defaultValue = 2


_CnrEnableDnsForwardersResp_Type.__name__ = "TruthValue"
_CnrEnableDnsForwardersResp_Object = MibScalar
cnrEnableDnsForwardersResp = _CnrEnableDnsForwardersResp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 21),
    _CnrEnableDnsForwardersResp_Type()
)
cnrEnableDnsForwardersResp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableDnsForwardersResp.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableDnsForwardersResp.setDescription("Indicates whether the ciscoNetRegDnsForwardersResp notification should be generated for this entity.")


class _CnrEnableHaDnsConfigErr_Type(TruthValue):
    """Custom type cnrEnableHaDnsConfigErr based on TruthValue"""
    defaultValue = 2


_CnrEnableHaDnsConfigErr_Type.__name__ = "TruthValue"
_CnrEnableHaDnsConfigErr_Object = MibScalar
cnrEnableHaDnsConfigErr = _CnrEnableHaDnsConfigErr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 22),
    _CnrEnableHaDnsConfigErr_Type()
)
cnrEnableHaDnsConfigErr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableHaDnsConfigErr.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableHaDnsConfigErr.setDescription("Indicates whether the ciscoNetRegHaDnsConfigErr notification should be generated for this entity. ")


class _CnrEnableFailoverSyncFailure_Type(TruthValue):
    """Custom type cnrEnableFailoverSyncFailure based on TruthValue"""
    defaultValue = 2


_CnrEnableFailoverSyncFailure_Type.__name__ = "TruthValue"
_CnrEnableFailoverSyncFailure_Object = MibScalar
cnrEnableFailoverSyncFailure = _CnrEnableFailoverSyncFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 1, 3, 23),
    _CnrEnableFailoverSyncFailure_Type()
)
cnrEnableFailoverSyncFailure.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnrEnableFailoverSyncFailure.setStatus("current")
if mibBuilder.loadTexts:
    cnrEnableFailoverSyncFailure.setDescription("Indicates whether the ciscoNetRegFailoverSyncFailure notification should be generated for this entity. ")
_CiscoNetRegMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoNetRegMIBNotificationPrefix = _CiscoNetRegMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2)
)
_CiscoNetRegMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoNetRegMIBNotifications = _CiscoNetRegMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0)
)
_CiscoNetworkRegistrarMIBConformance_ObjectIdentity = ObjectIdentity
ciscoNetworkRegistrarMIBConformance = _CiscoNetworkRegistrarMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 3)
)
_CiscoNetworkRegistrarMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoNetworkRegistrarMIBCompliances = _CiscoNetworkRegistrarMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 3, 1)
)
_CiscoNetworkRegistrarMIBGroups_ObjectIdentity = ObjectIdentity
ciscoNetworkRegistrarMIBGroups = _CiscoNetworkRegistrarMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 3, 2)
)

# Managed Objects groups

ciscoNetworkRegistrarDHCPScopeObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 3, 2, 1)
)
ciscoNetworkRegistrarDHCPScopeObjectsGroup.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrDHCPScopeFreeAddrLowThreshold"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrDHCPScopeFreeAddrHighThreshold"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrDHCPScopeFreeAddrValue"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrDHCPScopeFreeAddrUnits"))
)
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarDHCPScopeObjectsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarDHCPScopeObjectsGroup.setDescription("Network Registrar MIB objects used in DHCP scopes.")

ciscoNetworkRegistrarNotifObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 3, 2, 2)
)
ciscoNetworkRegistrarNotifObjectsGroup.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDupIpAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifMACAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDupIpAddressDetectedBy"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServer"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServerType"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifContestedIpAddress"))
)
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarNotifObjectsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarNotifObjectsGroup.setDescription("Network Registrar MIB objects used in notifications.")

ciscoNetworkRegistrarNotifCfgObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 3, 2, 3)
)
ciscoNetworkRegistrarNotifCfgObjectsGroup.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableFreeAddressLow"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableFreeAddressHigh"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableServerStart"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableServerStop"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableDNSQueueTooBig"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableOtherServerNotResponding"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableDuplicateAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableAddressConflict"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableOtherServerResponding"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableFailoverConfigMismatch"))
)
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarNotifCfgObjectsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarNotifCfgObjectsGroup.setDescription("Network Registrar MIB objects used to enable/disable notifications.")

ciscoNetRegistrarNotifInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 3, 2, 5)
)
ciscoNetRegistrarNotifInfoGroup.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDupIpAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifMACAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServer"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServerType"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDupIpAddressDetectedBy"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifContestedIpAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPScopeFreeAddrLow"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPScopeFreeAddrHigh"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPScopeFreeAddrValue"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPThresholdType"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPThresholdValue"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPScopeName"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifPrimarySubnetNumber"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifRelatedServerType"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsServerIpAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifZoneName"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsRemoteServersList"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifIPv6Server"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifFailoverPairName"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifFailoverCfgErrType"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsServerIp6Address"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifMainIPAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifMainIPv6Address"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifBackupIPAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifBackupIPv6Address"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifSyncDirection"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifSyncError"))
)
if mibBuilder.loadTexts:
    ciscoNetRegistrarNotifInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNetRegistrarNotifInfoGroup.setDescription("The objects in this group are used provide information to be included in notifications.")

ciscoNetRegistrarNotEnableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 3, 2, 6)
)
ciscoNetRegistrarNotEnableGroup.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableServerStart"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableServerStop"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableDNSQueueTooBig"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableDuplicateAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableAddressConflict"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableFailoverConfigMismatch"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableFreeAddrLow"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableFreeAddrHigh"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableOtherServerNotResp"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableOtherServerResp"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableHaDnsPartnerDown"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableHaDnsPartnerUp"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableMastersNotResp"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableMastersResp"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableSecondaryZoneExpired"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableDnsForwardersNotResp"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableDnsForwardersResp"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableHaDnsConfigErr"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrEnableFailoverSyncFailure"))
)
if mibBuilder.loadTexts:
    ciscoNetRegistrarNotEnableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNetRegistrarNotEnableGroup.setDescription("The objects in this group are used to control the generations of notifications.")


# Notification objects

ciscoNetRegFreeAddressLow = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 1)
)
ciscoNetRegFreeAddressLow.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrDHCPScopeFreeAddrLowThreshold"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrDHCPScopeFreeAddrValue"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrDHCPScopeFreeAddrUnits"))
)
if mibBuilder.loadTexts:
    ciscoNetRegFreeAddressLow.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNetRegFreeAddressLow.setDescription("This notification signifies that the number of available IP addresses for a particular scope has fallen below the value of cnrDHCPScopeFreeAddrLowThreshold for that scope. This notification has been replaced by the ciscoNetRegFreeAddrLowThreshold notification. ")

ciscoNetRegFreeAddressHigh = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 2)
)
ciscoNetRegFreeAddressHigh.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrDHCPScopeFreeAddrHighThreshold"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrDHCPScopeFreeAddrValue"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrDHCPScopeFreeAddrUnits"))
)
if mibBuilder.loadTexts:
    ciscoNetRegFreeAddressHigh.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNetRegFreeAddressHigh.setDescription("This notification signifies that the number of available IP addresses for a particular scope has risen above the value of cnrDHCPScopeFreeAddrHighThreshold for that scope. This notification has been replaced by the ciscoNetRegFreeAddrHighThreshold notification.")

ciscoNetRegServerStart = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 3)
)
ciscoNetRegServerStart.setObjects(
    ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServerType")
)
if mibBuilder.loadTexts:
    ciscoNetRegServerStart.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegServerStart.setDescription("This notification signifies that the server of the specified type has started on the host from which this notification has been sent.")

ciscoNetRegServerStop = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 4)
)
ciscoNetRegServerStop.setObjects(
    ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServerType")
)
if mibBuilder.loadTexts:
    ciscoNetRegServerStop.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegServerStop.setDescription("This notification signifies that the server of the specified type has stopped normally on the host from which this notification has been sent.")

ciscoNetRegDNSQueueTooBig = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 5)
)
if mibBuilder.loadTexts:
    ciscoNetRegDNSQueueTooBig.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegDNSQueueTooBig.setDescription("This notification indicates that the number of pending DNS updates has reached its limit. Successive updates may be dropped, and DHCP may stop responding to client requests until this problem has cleared.")

ciscoNetRegOtherServerNotResponding = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 6)
)
ciscoNetRegOtherServerNotResponding.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServer"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServerType"))
)
if mibBuilder.loadTexts:
    ciscoNetRegOtherServerNotResponding.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNetRegOtherServerNotResponding.setDescription("This notification signifies that a server is not responding to updates from the DHCP server. The identity of the server is given by the cnrNotifServer object. The type of the server is given by the cnrNotifServerType object. This notification has been replaced by the ciscoNetRegOtherServerNotResp notification.")

ciscoNetRegDuplicateAddress = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 7)
)
ciscoNetRegDuplicateAddress.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDupIpAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifMACAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDupIpAddressDetectedBy"))
)
if mibBuilder.loadTexts:
    ciscoNetRegDuplicateAddress.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegDuplicateAddress.setDescription("This notification signifies that a duplicate IP address has been detected. The DHCP server can detect this condition through the ping-before-offer mechanism. Alternatively, the client may have sent a DHCPDECLINE back to the server; this is assumed to be the result of the client detecting that the address was in use. In either case, the DHCP server marks the IP address as unavailable for leasing to clients. The cnrNotifDupIpAddressDetectedBy object indicates whether the client or server detected this condition.")

ciscoNetRegAddressConflict = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 8)
)
ciscoNetRegAddressConflict.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifContestedIpAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServer"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifIPv6Server"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifFailoverPairName"))
)
if mibBuilder.loadTexts:
    ciscoNetRegAddressConflict.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegAddressConflict.setDescription("This notification indicates that the DHCP server on this host, and a DHCP server on another host, have claimed ownership for the same IP address. The cnrNotifContestedIpAddress object indicates which address is under contention. The cnrNotifServer or cnrNotifIPv6Server object indicates with which other server a conflict was detected. The cnrNotifFailoverPairName object indicates failover pair name.")

ciscoNetRegOtherServerResponding = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 9)
)
ciscoNetRegOtherServerResponding.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServer"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServerType"))
)
if mibBuilder.loadTexts:
    ciscoNetRegOtherServerResponding.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNetRegOtherServerResponding.setDescription("This notification signifies that a server which had formerly been in a 'not responding' state is now responding to updates from the CNR protocol server. The identity of the server is given by the cnrNotifServer object. The type of the server is given by the cnrNotifServerType object. NOTE: One should not rely on recieving this notification as an indication that all is well with the network. Several conditions, including restart of the CNR protocol server, could result in either multiple ciscoNetRegOtherServerNotResponding notifications being sent, or in a ciscoNetRegOtherServerResponding notification NOT being sent. This notification has been replaced by the ciscoNetRegOtherServerResp notification. ")

ciscoNetRegFailoverConfigMismatch = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 10)
)
ciscoNetRegFailoverConfigMismatch.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServer"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifIPv6Server"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifFailoverPairName"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifFailoverCfgErrType"))
)
if mibBuilder.loadTexts:
    ciscoNetRegFailoverConfigMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegFailoverConfigMismatch.setDescription("This notification signifies that a server has detected via the failover protocol that its configuration does not match that of its failover peer, and that reliable DHCP operation in the event of a server failure may not be possible. The identity of the peer server is given by the cnrNotifServer or cnrNotifIPv6Server object. The cnrNotifFailoverPairName object indicates failover pair name. The cnrNotifFailoverCfgErrType object indicates failover configuration error type.")

ciscoNetRegFreeAddrLowThreshold = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 11)
)
ciscoNetRegFreeAddrLowThreshold.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPScopeFreeAddrLow"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPScopeFreeAddrValue"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPScopeName"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifPrimarySubnetNumber"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPThresholdType"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPThresholdValue"))
)
if mibBuilder.loadTexts:
    ciscoNetRegFreeAddrLowThreshold.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegFreeAddrLowThreshold.setDescription("This notification signifies that the number of available IP addresses for a particular scope has fallen below the value of cnrNotifDHCPScopeFreeAddrLow for that scope. This notification signals a shortage of addresses. The shortage will continue until the number of free addresses has reached or exceeded the number specified by the cnrNotifDHCPScopeFreeAddrHigh object. This notification will only be generated when the shortages of IP addresses in first encountered. If the threshold type is scope or subnet, then the value is the primary or secondary subnet number, and if the type is selection-tag, then the value is the selection tag list.")

ciscoNetRegFreeAddrHighThreshold = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 12)
)
ciscoNetRegFreeAddrHighThreshold.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPScopeFreeAddrHigh"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPScopeFreeAddrValue"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPScopeName"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifPrimarySubnetNumber"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPThresholdType"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDHCPThresholdValue"))
)
if mibBuilder.loadTexts:
    ciscoNetRegFreeAddrHighThreshold.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegFreeAddrHighThreshold.setDescription("This notification signifies that the shortage of available IP addresses for a particular scope is over and generated when the number of free addresses for that scope reaches or exceed value specified by the cnrNotifDHCPScopeFreeAddrHigh. This notification will only be generated when crossing the threshold specified by the cnrNotifDHCPScopeFreeAddrHigh object indicates the end of IP address shortage. If the threshold type is scope or subnet, then the value is the primary or secondary subnet number, and if the type is selection-tag, then the value is the selection tag list.")

ciscoNetRegOtherServerNotResp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 13)
)
ciscoNetRegOtherServerNotResp.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServer"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifRelatedServerType"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifIPv6Server"))
)
if mibBuilder.loadTexts:
    ciscoNetRegOtherServerNotResp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegOtherServerNotResp.setDescription("This notification signifies that a server is not responding to updates from the DHCP server. This notification will be generated when this error is first encountered and suppressed until the the normal reponse from server has been established as indicated by the ciscoNetRegOtherServerResp. notification. The identity of the server is given by the cnrNotifServer or cnrNotifIPv6Server object. The type of the server is indicated by the cnrNotifRelatedServerType object.")

ciscoNetRegOtherServerResp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 14)
)
ciscoNetRegOtherServerResp.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServer"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifRelatedServerType"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifIPv6Server"))
)
if mibBuilder.loadTexts:
    ciscoNetRegOtherServerResp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegOtherServerResp.setDescription("This notification signifies that a server is now responding to updates from the DHCP server. This notification will be generated when normal operation is resumed after generation of the ciscoNetRegOtherServerNotResp notification. The identity of the server is given by the cnrNotifServer or cnrNotifIPv6Server object. The type of the server is indicated by the cnrNotifRelatedServerType object. NOTE: One should not rely on recieving this notification as an indication that all is well with the network. Several conditions, including restart of the CNR protocol server, could result in either multiple ciscoNetRegOtherServerNotResp notifications being sent, or in a ciscoNetRegOtherServerResp notification NOT being sent.")

ciscoNetRegHaDnsPartnerDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 15)
)
ciscoNetRegHaDnsPartnerDown.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServer"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifIPv6Server"))
)
if mibBuilder.loadTexts:
    ciscoNetRegHaDnsPartnerDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegHaDnsPartnerDown.setDescription("This notification signifies that communication with a HA-DNS (High Availability DNS) server's partner has been interrupted. The identity of the HA-DNS partner server is given by the cnrNotifServer or cnrNotifIPv6Server object.")

ciscoNetRegHaDnsPartnerUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 16)
)
ciscoNetRegHaDnsPartnerUp.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServer"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifIPv6Server"))
)
if mibBuilder.loadTexts:
    ciscoNetRegHaDnsPartnerUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegHaDnsPartnerUp.setDescription("This notification signifies that communication with a HA-DNS server's partner has been restored. The identity of the HA-DNS partner server is given by the cnrNotifServer or cnrNotifIPv6Server object.")

ciscoNetRegMastersNotResp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 17)
)
ciscoNetRegMastersNotResp.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsServerIpAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsServerIp6Address"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifZoneName"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsRemoteServersList"))
)
if mibBuilder.loadTexts:
    ciscoNetRegMastersNotResp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegMastersNotResp.setDescription("This notification indicates that a DNS secondary server cannot reach any of its configured masters to obtain a zone transfer. Once this situation is encountered generation of this notification will be suppressed until a complete zone transfer has completed as indicated by the ciscoNetRegMastersResp notification. The identity of the secondary server is given by cnrNotifDnsServerIpAddress or cnrNotifDnsServerIp6Address; the identity of the master servers is given by the cnrNotifDnsRemoteServersList; and the zone is given by cnrNotifZoneName.")

ciscoNetRegMastersResp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 18)
)
ciscoNetRegMastersResp.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsServerIpAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsServerIp6Address"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifZoneName"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsRemoteServersList"))
)
if mibBuilder.loadTexts:
    ciscoNetRegMastersResp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegMastersResp.setDescription("This notification indicates that a DNS secondary server reached at least one of its configured masters and obtained a zone transfer. This notification is generated the first time sucessful zone transfer completed after a prior request for zone transfer failed because master server could not reached. The identity of the secondary server is given by cnrNotifDnsServerIpAddress or cnrNotifDnsServerIp6Address; the identity of the master servers is given by the cnrNotifDnsRemoteServersList; and the zone is given by cnrNotifZoneName object.")

ciscoNetRegSecondaryZonesExpired = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 19)
)
ciscoNetRegSecondaryZonesExpired.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsServerIpAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsServerIp6Address"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifZoneName"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsRemoteServersList"))
)
if mibBuilder.loadTexts:
    ciscoNetRegSecondaryZonesExpired.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegSecondaryZonesExpired.setDescription("This notification indicates that a DNS secondary server was unable to reach any primaries, and that a zone has expired because the TTL has passed. The identity of the DNS secondary server is given by cnrNotifDnsServerIpAddress or cnrNotifDnsServerIp6Address; the identity of the master servers is given by the cnrNotifDnsRemoteServersList; and the zone is given by cnrNotifZoneName object.")

ciscoNetRegDnsForwardersNotResp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 20)
)
ciscoNetRegDnsForwardersNotResp.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsServerIpAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsRemoteServersList"))
)
if mibBuilder.loadTexts:
    ciscoNetRegDnsForwardersNotResp.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNetRegDnsForwardersNotResp.setDescription("This notification indicates that a DNS recursive resolver was not able to reach any of its configured forwarders. Once this situation is encountered generation of this notification will be suppressed until normal operation is resumed as indicated by the ciscoNetRegDnsForwardersResp notification. The identity of the affected DNS resolving server is given by cnrNotifDnsServerIpAddress and the identity of the forwarders is given by the cnrRemoteServersList object.")

ciscoNetRegDnsForwardersResp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 21)
)
ciscoNetRegDnsForwardersResp.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsServerIpAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifDnsRemoteServersList"))
)
if mibBuilder.loadTexts:
    ciscoNetRegDnsForwardersResp.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNetRegDnsForwardersResp.setDescription("This notification indicates that a DNS recursive resolver was able to reach at least one of its configured forwarders and indicates start of normal operation. This notification is generated the first time normal operation is established after a DNS recursive resolver was not able to reach any of its configured forwarders. The identity of the affected DNS resolving server is given by cnrNotifDnsServerIpAddress and the identity of the forwarders is given by the cnrRemoteServersList object.")

ciscoNetRegHaDnsConfigErr = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 22)
)
ciscoNetRegHaDnsConfigErr.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifServer"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifZoneName"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifIPv6Server"))
)
if mibBuilder.loadTexts:
    ciscoNetRegHaDnsConfigErr.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegHaDnsConfigErr.setDescription("This notification indicates a configuration mismatch between two HA-DNS partners. The first zone that has a mismatch will be reported and is denoted by cnrNotifZoneName and the server with the configuration error is denoted by cnrNotifServer or cnrNotifIPv6Server object.")

ciscoNetRegFailoverSyncFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 2, 0, 23)
)
ciscoNetRegFailoverSyncFailure.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifFailoverPairName"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifMainIPAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifMainIPv6Address"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifBackupIPAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifBackupIPv6Address"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifSyncDirection"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "cnrNotifSyncError"))
)
if mibBuilder.loadTexts:
    ciscoNetRegFailoverSyncFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegFailoverSyncFailure.setDescription("This notification indicates sync operation failure between failover pair. Failure reason is denoted by cnrNotifSyncError. cnrNotifFailoverPairName specifies the failover pair name. cnrNotifMainIPAddress and cnrNotifMainIPv6Address specifies the main server IPv4 and IPv6 address respectively. cnrNotifBackupIPAddress and cnrNotifBackupIPv6Address specifies the backup server IPv4 and IPv6 address respectively. cnrNotifSyncDirection indicates the direction of sync operation.")


# Notifications groups

ciscoNetworkRegistrarNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 3, 2, 4)
)
ciscoNetworkRegistrarNotificationsGroup.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegFreeAddressLow"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegFreeAddressHigh"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegServerStart"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegServerStop"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegDNSQueueTooBig"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegOtherServerNotResponding"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegDuplicateAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegAddressConflict"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegOtherServerResponding"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegFailoverConfigMismatch"))
)
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarNotificationsGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarNotificationsGroup.setDescription("Notifications which are implemented by the Cisco Network Registrar agent.")

ciscoNetRegistrarNotificatGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 3, 2, 7)
)
ciscoNetRegistrarNotificatGroup.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegServerStart"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegServerStop"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegDNSQueueTooBig"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegFreeAddrLowThreshold"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegFreeAddrHighThreshold"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegAddressConflict"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegDuplicateAddress"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegOtherServerNotResp"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegOtherServerResp"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegFailoverConfigMismatch"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegHaDnsPartnerDown"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegHaDnsPartnerUp"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegMastersNotResp"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegMastersResp"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegSecondaryZonesExpired"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegDnsForwardersNotResp"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegDnsForwardersResp"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegHaDnsConfigErr"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegFailoverSyncFailure"))
)
if mibBuilder.loadTexts:
    ciscoNetRegistrarNotificatGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetRegistrarNotificatGroup.setDescription("Notifications which are implemented by the Cisco Network Registrar.")


# Agent capabilities


# Module compliance

ciscoNetworkRegistrarMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 3, 1, 1)
)
ciscoNetworkRegistrarMIBCompliance.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetworkRegistrarDHCPScopeObjectsGroup"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetworkRegistrarNotifObjectsGroup"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetworkRegistrarNotifCfgObjectsGroup"))
)
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Network Registrar MIB")

ciscoNetworkRegistrarMIBCompRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 120, 3, 1, 2)
)
ciscoNetworkRegistrarMIBCompRev1.setObjects(
      *(("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegistrarNotifInfoGroup"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegistrarNotEnableGroup"),
        ("CISCO-NETWORK-REGISTRAR-MIB", "ciscoNetRegistrarNotificatGroup"))
)
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarMIBCompRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNetworkRegistrarMIBCompRev1.setDescription("The compliance statement for entities which implement the Cisco Network Registrar MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-NETWORK-REGISTRAR-MIB",
    **{"CnrPhysAddress": CnrPhysAddress,
       "ciscoNetworkRegistrarMIB": ciscoNetworkRegistrarMIB,
       "ciscoNetworkRegistrarMIBObjects": ciscoNetworkRegistrarMIBObjects,
       "cnrDHCP": cnrDHCP,
       "cnrDHCPScopeTable": cnrDHCPScopeTable,
       "cnrDHCPScopeEntry": cnrDHCPScopeEntry,
       "cnrDHCPScopeName": cnrDHCPScopeName,
       "cnrDHCPScopeFreeAddrLowThreshold": cnrDHCPScopeFreeAddrLowThreshold,
       "cnrDHCPScopeFreeAddrHighThreshold": cnrDHCPScopeFreeAddrHighThreshold,
       "cnrDHCPScopeFreeAddrValue": cnrDHCPScopeFreeAddrValue,
       "cnrDHCPScopeFreeAddrUnits": cnrDHCPScopeFreeAddrUnits,
       "cnrNotifObjects": cnrNotifObjects,
       "cnrNotifDupIpAddress": cnrNotifDupIpAddress,
       "cnrNotifMACAddress": cnrNotifMACAddress,
       "cnrNotifServer": cnrNotifServer,
       "cnrNotifServerType": cnrNotifServerType,
       "cnrNotifDupIpAddressDetectedBy": cnrNotifDupIpAddressDetectedBy,
       "cnrNotifContestedIpAddress": cnrNotifContestedIpAddress,
       "cnrNotifDHCPScopeFreeAddrLow": cnrNotifDHCPScopeFreeAddrLow,
       "cnrNotifDHCPScopeFreeAddrHigh": cnrNotifDHCPScopeFreeAddrHigh,
       "cnrNotifDHCPScopeFreeAddrValue": cnrNotifDHCPScopeFreeAddrValue,
       "cnrNotifDHCPThresholdType": cnrNotifDHCPThresholdType,
       "cnrNotifDHCPThresholdValue": cnrNotifDHCPThresholdValue,
       "cnrNotifDHCPScopeName": cnrNotifDHCPScopeName,
       "cnrNotifPrimarySubnetNumber": cnrNotifPrimarySubnetNumber,
       "cnrNotifRelatedServerType": cnrNotifRelatedServerType,
       "cnrNotifDnsServerIpAddress": cnrNotifDnsServerIpAddress,
       "cnrNotifZoneName": cnrNotifZoneName,
       "cnrNotifDnsRemoteServersList": cnrNotifDnsRemoteServersList,
       "cnrNotifIPv6Server": cnrNotifIPv6Server,
       "cnrNotifFailoverPairName": cnrNotifFailoverPairName,
       "cnrNotifFailoverCfgErrType": cnrNotifFailoverCfgErrType,
       "cnrNotifDnsServerIp6Address": cnrNotifDnsServerIp6Address,
       "cnrNotifMainIPAddress": cnrNotifMainIPAddress,
       "cnrNotifMainIPv6Address": cnrNotifMainIPv6Address,
       "cnrNotifBackupIPAddress": cnrNotifBackupIPAddress,
       "cnrNotifBackupIPv6Address": cnrNotifBackupIPv6Address,
       "cnrNotifSyncDirection": cnrNotifSyncDirection,
       "cnrNotifSyncError": cnrNotifSyncError,
       "cnrNotifCfgObjects": cnrNotifCfgObjects,
       "cnrEnableFreeAddressLow": cnrEnableFreeAddressLow,
       "cnrEnableFreeAddressHigh": cnrEnableFreeAddressHigh,
       "cnrEnableServerStart": cnrEnableServerStart,
       "cnrEnableServerStop": cnrEnableServerStop,
       "cnrEnableDNSQueueTooBig": cnrEnableDNSQueueTooBig,
       "cnrEnableOtherServerNotResponding": cnrEnableOtherServerNotResponding,
       "cnrEnableDuplicateAddress": cnrEnableDuplicateAddress,
       "cnrEnableAddressConflict": cnrEnableAddressConflict,
       "cnrEnableOtherServerResponding": cnrEnableOtherServerResponding,
       "cnrEnableFailoverConfigMismatch": cnrEnableFailoverConfigMismatch,
       "cnrEnableFreeAddrLow": cnrEnableFreeAddrLow,
       "cnrEnableFreeAddrHigh": cnrEnableFreeAddrHigh,
       "cnrEnableOtherServerNotResp": cnrEnableOtherServerNotResp,
       "cnrEnableOtherServerResp": cnrEnableOtherServerResp,
       "cnrEnableHaDnsPartnerDown": cnrEnableHaDnsPartnerDown,
       "cnrEnableHaDnsPartnerUp": cnrEnableHaDnsPartnerUp,
       "cnrEnableMastersNotResp": cnrEnableMastersNotResp,
       "cnrEnableMastersResp": cnrEnableMastersResp,
       "cnrEnableSecondaryZoneExpired": cnrEnableSecondaryZoneExpired,
       "cnrEnableDnsForwardersNotResp": cnrEnableDnsForwardersNotResp,
       "cnrEnableDnsForwardersResp": cnrEnableDnsForwardersResp,
       "cnrEnableHaDnsConfigErr": cnrEnableHaDnsConfigErr,
       "cnrEnableFailoverSyncFailure": cnrEnableFailoverSyncFailure,
       "ciscoNetRegMIBNotificationPrefix": ciscoNetRegMIBNotificationPrefix,
       "ciscoNetRegMIBNotifications": ciscoNetRegMIBNotifications,
       "ciscoNetRegFreeAddressLow": ciscoNetRegFreeAddressLow,
       "ciscoNetRegFreeAddressHigh": ciscoNetRegFreeAddressHigh,
       "ciscoNetRegServerStart": ciscoNetRegServerStart,
       "ciscoNetRegServerStop": ciscoNetRegServerStop,
       "ciscoNetRegDNSQueueTooBig": ciscoNetRegDNSQueueTooBig,
       "ciscoNetRegOtherServerNotResponding": ciscoNetRegOtherServerNotResponding,
       "ciscoNetRegDuplicateAddress": ciscoNetRegDuplicateAddress,
       "ciscoNetRegAddressConflict": ciscoNetRegAddressConflict,
       "ciscoNetRegOtherServerResponding": ciscoNetRegOtherServerResponding,
       "ciscoNetRegFailoverConfigMismatch": ciscoNetRegFailoverConfigMismatch,
       "ciscoNetRegFreeAddrLowThreshold": ciscoNetRegFreeAddrLowThreshold,
       "ciscoNetRegFreeAddrHighThreshold": ciscoNetRegFreeAddrHighThreshold,
       "ciscoNetRegOtherServerNotResp": ciscoNetRegOtherServerNotResp,
       "ciscoNetRegOtherServerResp": ciscoNetRegOtherServerResp,
       "ciscoNetRegHaDnsPartnerDown": ciscoNetRegHaDnsPartnerDown,
       "ciscoNetRegHaDnsPartnerUp": ciscoNetRegHaDnsPartnerUp,
       "ciscoNetRegMastersNotResp": ciscoNetRegMastersNotResp,
       "ciscoNetRegMastersResp": ciscoNetRegMastersResp,
       "ciscoNetRegSecondaryZonesExpired": ciscoNetRegSecondaryZonesExpired,
       "ciscoNetRegDnsForwardersNotResp": ciscoNetRegDnsForwardersNotResp,
       "ciscoNetRegDnsForwardersResp": ciscoNetRegDnsForwardersResp,
       "ciscoNetRegHaDnsConfigErr": ciscoNetRegHaDnsConfigErr,
       "ciscoNetRegFailoverSyncFailure": ciscoNetRegFailoverSyncFailure,
       "ciscoNetworkRegistrarMIBConformance": ciscoNetworkRegistrarMIBConformance,
       "ciscoNetworkRegistrarMIBCompliances": ciscoNetworkRegistrarMIBCompliances,
       "ciscoNetworkRegistrarMIBCompliance": ciscoNetworkRegistrarMIBCompliance,
       "ciscoNetworkRegistrarMIBCompRev1": ciscoNetworkRegistrarMIBCompRev1,
       "ciscoNetworkRegistrarMIBGroups": ciscoNetworkRegistrarMIBGroups,
       "ciscoNetworkRegistrarDHCPScopeObjectsGroup": ciscoNetworkRegistrarDHCPScopeObjectsGroup,
       "ciscoNetworkRegistrarNotifObjectsGroup": ciscoNetworkRegistrarNotifObjectsGroup,
       "ciscoNetworkRegistrarNotifCfgObjectsGroup": ciscoNetworkRegistrarNotifCfgObjectsGroup,
       "ciscoNetworkRegistrarNotificationsGroup": ciscoNetworkRegistrarNotificationsGroup,
       "ciscoNetRegistrarNotifInfoGroup": ciscoNetRegistrarNotifInfoGroup,
       "ciscoNetRegistrarNotEnableGroup": ciscoNetRegistrarNotEnableGroup,
       "ciscoNetRegistrarNotificatGroup": ciscoNetRegistrarNotificatGroup}
)
