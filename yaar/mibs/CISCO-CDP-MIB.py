# SNMP MIB module (CISCO-CDP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CDP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:27 2026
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

(CiscoNetworkAddress,
 CiscoNetworkProtocol) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoNetworkAddress",
    "CiscoNetworkProtocol")

(VlanIndex,) = mibBuilder.importSymbols(
    "CISCO-VTP-MIB",
    "VlanIndex")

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
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoCdpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 23)
)
if mibBuilder.loadTexts:
    ciscoCdpMIB.setRevisions(
        ("2005-03-21 00:00",
         "2005-03-14 00:00",
         "2001-11-23 00:00",
         "2001-04-23 00:00",
         "2000-11-22 00:00",
         "1998-12-10 00:00",
         "1998-09-16 00:00",
         "1996-07-08 00:00",
         "1995-08-15 00:00",
         "1995-07-27 00:00",
         "1995-01-25 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCdpMIB.setLastUpdated("200503210000Z")
if mibBuilder.loadTexts:
    ciscoCdpMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoCdpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoCdpMIB.setDescription("The MIB module for management of the Cisco Discovery Protocol in Cisco devices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCdpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCdpMIBObjects = _CiscoCdpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1)
)
_CdpInterface_ObjectIdentity = ObjectIdentity
cdpInterface = _CdpInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 1)
)
_CdpInterfaceTable_Object = MibTable
cdpInterfaceTable = _CdpInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cdpInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    cdpInterfaceTable.setDescription("The (conceptual) table containing the status of CDP on the device's interfaces.")
_CdpInterfaceEntry_Object = MibTableRow
cdpInterfaceEntry = _CdpInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 1, 1, 1)
)
cdpInterfaceEntry.setIndexNames(
    (0, "CISCO-CDP-MIB", "cdpInterfaceIfIndex"),
)
if mibBuilder.loadTexts:
    cdpInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdpInterfaceEntry.setDescription("An entry (conceptual row) in the cdpInterfaceTable, containing the status of CDP on an interface.")


class _CdpInterfaceIfIndex_Type(Integer32):
    """Custom type cdpInterfaceIfIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CdpInterfaceIfIndex_Type.__name__ = "Integer32"
_CdpInterfaceIfIndex_Object = MibTableColumn
cdpInterfaceIfIndex = _CdpInterfaceIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 1, 1, 1, 1),
    _CdpInterfaceIfIndex_Type()
)
cdpInterfaceIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdpInterfaceIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdpInterfaceIfIndex.setDescription("The ifIndex value of the local interface. For 802.3 Repeaters on which the repeater ports do not have ifIndex values assigned, this value is a unique value for the port, and greater than any ifIndex value supported by the repeater; in this case, the specific port is indicated by corresponding values of cdpInterfaceGroup and cdpInterfacePort, where these values correspond to the group number and port number values of RFC 1516.")
_CdpInterfaceEnable_Type = TruthValue
_CdpInterfaceEnable_Object = MibTableColumn
cdpInterfaceEnable = _CdpInterfaceEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 1, 1, 1, 2),
    _CdpInterfaceEnable_Type()
)
cdpInterfaceEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdpInterfaceEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdpInterfaceEnable.setDescription("An indication of whether the Cisco Discovery Protocol is currently running on this interface. This variable has no effect when CDP is disabled (cdpGlobalRun = FALSE).")


class _CdpInterfaceMessageInterval_Type(Integer32):
    """Custom type cdpInterfaceMessageInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 254),
    )


_CdpInterfaceMessageInterval_Type.__name__ = "Integer32"
_CdpInterfaceMessageInterval_Object = MibTableColumn
cdpInterfaceMessageInterval = _CdpInterfaceMessageInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 1, 1, 1, 3),
    _CdpInterfaceMessageInterval_Type()
)
cdpInterfaceMessageInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdpInterfaceMessageInterval.setStatus("obsolete")
if mibBuilder.loadTexts:
    cdpInterfaceMessageInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cdpInterfaceMessageInterval.setDescription("The interval at which CDP messages are to be generated on this interface. The default value is 60 seconds.")
_CdpInterfaceGroup_Type = Integer32
_CdpInterfaceGroup_Object = MibTableColumn
cdpInterfaceGroup = _CdpInterfaceGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 1, 1, 1, 4),
    _CdpInterfaceGroup_Type()
)
cdpInterfaceGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpInterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdpInterfaceGroup.setDescription("This object is only relevant to interfaces which are repeater ports on 802.3 repeaters. In this situation, it indicates the RFC1516 group number of the repeater port which corresponds to this interface.")
_CdpInterfacePort_Type = Integer32
_CdpInterfacePort_Object = MibTableColumn
cdpInterfacePort = _CdpInterfacePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 1, 1, 1, 5),
    _CdpInterfacePort_Type()
)
cdpInterfacePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpInterfacePort.setStatus("current")
if mibBuilder.loadTexts:
    cdpInterfacePort.setDescription("This object is only relevant to interfaces which are repeater ports on 802.3 repeaters. In this situation, it indicates the RFC1516 port number of the repeater port which corresponds to this interface.")
_CdpInterfaceName_Type = DisplayString
_CdpInterfaceName_Object = MibTableColumn
cdpInterfaceName = _CdpInterfaceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 1, 1, 1, 6),
    _CdpInterfaceName_Type()
)
cdpInterfaceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpInterfaceName.setStatus("current")
if mibBuilder.loadTexts:
    cdpInterfaceName.setDescription("The name of the local interface as advertised by CDP in the Port-ID TLV")
_CdpInterfaceExtTable_Object = MibTable
cdpInterfaceExtTable = _CdpInterfaceExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cdpInterfaceExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cdpInterfaceExtTable.setDescription("This table contains the additional CDP configuration on the device's interfaces.")
_CdpInterfaceExtEntry_Object = MibTableRow
cdpInterfaceExtEntry = _CdpInterfaceExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 1, 2, 1)
)
cdpInterfaceExtEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cdpInterfaceExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdpInterfaceExtEntry.setDescription("An entry in the cdpInterfaceExtTable contains the values configured for Extented Trust TLV and COS (Class of Service) for Untrusted Ports TLV on an interface which supports the sending of these TLVs.")


class _CdpInterfaceExtendedTrust_Type(Integer32):
    """Custom type cdpInterfaceExtendedTrust based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("trusted", 1),
          ("noTrust", 2))
    )


_CdpInterfaceExtendedTrust_Type.__name__ = "Integer32"
_CdpInterfaceExtendedTrust_Object = MibTableColumn
cdpInterfaceExtendedTrust = _CdpInterfaceExtendedTrust_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 1, 2, 1, 1),
    _CdpInterfaceExtendedTrust_Type()
)
cdpInterfaceExtendedTrust.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdpInterfaceExtendedTrust.setStatus("current")
if mibBuilder.loadTexts:
    cdpInterfaceExtendedTrust.setDescription("Indicates the value to be sent by Extended Trust TLV. If trusted(1) is configured, the value of Extended Trust TLV is one byte in length with its least significant bit equal to 1 to indicate extended trust. All other bits are 0. If noTrust(2) is configured, the value of Extended Trust TLV is one byte in length with its least significant bit equal to 0 to indicate no extended trust. All other bits are 0.")


class _CdpInterfaceCosForUntrustedPort_Type(Unsigned32):
    """Custom type cdpInterfaceCosForUntrustedPort based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CdpInterfaceCosForUntrustedPort_Type.__name__ = "Unsigned32"
_CdpInterfaceCosForUntrustedPort_Object = MibTableColumn
cdpInterfaceCosForUntrustedPort = _CdpInterfaceCosForUntrustedPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 1, 2, 1, 2),
    _CdpInterfaceCosForUntrustedPort_Type()
)
cdpInterfaceCosForUntrustedPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdpInterfaceCosForUntrustedPort.setStatus("current")
if mibBuilder.loadTexts:
    cdpInterfaceCosForUntrustedPort.setDescription("Indicates the value to be sent by COS for Untrusted Ports TLV.")
_CdpCache_ObjectIdentity = ObjectIdentity
cdpCache = _CdpCache_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2)
)
_CdpCacheTable_Object = MibTable
cdpCacheTable = _CdpCacheTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cdpCacheTable.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheTable.setDescription("The (conceptual) table containing the cached information obtained via receiving CDP messages.")
_CdpCacheEntry_Object = MibTableRow
cdpCacheEntry = _CdpCacheEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1)
)
cdpCacheEntry.setIndexNames(
    (0, "CISCO-CDP-MIB", "cdpCacheIfIndex"),
    (0, "CISCO-CDP-MIB", "cdpCacheDeviceIndex"),
)
if mibBuilder.loadTexts:
    cdpCacheEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheEntry.setDescription("An entry (conceptual row) in the cdpCacheTable, containing the information received via CDP on one interface from one device. Entries appear when a CDP advertisement is received from a neighbor device. Entries disappear when CDP is disabled on the interface, or globally.")


class _CdpCacheIfIndex_Type(Integer32):
    """Custom type cdpCacheIfIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CdpCacheIfIndex_Type.__name__ = "Integer32"
_CdpCacheIfIndex_Object = MibTableColumn
cdpCacheIfIndex = _CdpCacheIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 1),
    _CdpCacheIfIndex_Type()
)
cdpCacheIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdpCacheIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheIfIndex.setDescription("Normally, the ifIndex value of the local interface. For 802.3 Repeaters for which the repeater ports do not have ifIndex values assigned, this value is a unique value for the port, and greater than any ifIndex value supported by the repeater; the specific port number in this case, is given by the corresponding value of cdpInterfacePort.")


class _CdpCacheDeviceIndex_Type(Integer32):
    """Custom type cdpCacheDeviceIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CdpCacheDeviceIndex_Type.__name__ = "Integer32"
_CdpCacheDeviceIndex_Object = MibTableColumn
cdpCacheDeviceIndex = _CdpCacheDeviceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 2),
    _CdpCacheDeviceIndex_Type()
)
cdpCacheDeviceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdpCacheDeviceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheDeviceIndex.setDescription("A unique value for each device from which CDP messages are being received.")
_CdpCacheAddressType_Type = CiscoNetworkProtocol
_CdpCacheAddressType_Object = MibTableColumn
cdpCacheAddressType = _CdpCacheAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 3),
    _CdpCacheAddressType_Type()
)
cdpCacheAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheAddressType.setDescription("An indication of the type of address contained in the corresponding instance of cdpCacheAddress.")
_CdpCacheAddress_Type = CiscoNetworkAddress
_CdpCacheAddress_Object = MibTableColumn
cdpCacheAddress = _CdpCacheAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 4),
    _CdpCacheAddress_Type()
)
cdpCacheAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheAddress.setDescription("The (first) network-layer address of the device as reported in the Address TLV of the most recently received CDP message. For example, if the corresponding instance of cacheAddressType had the value 'ip(1)', then this object would be an IPv4-address. If the neighbor device is SNMP-manageable, it is supposed to generate its CDP messages such that this address is one at which it will receive SNMP messages. Use cdpCtAddressTable to extract the remaining addresses from the Address TLV received most recently.")
_CdpCacheVersion_Type = DisplayString
_CdpCacheVersion_Object = MibTableColumn
cdpCacheVersion = _CdpCacheVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 5),
    _CdpCacheVersion_Type()
)
cdpCacheVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheVersion.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheVersion.setDescription("The Version string as reported in the most recent CDP message. The zero-length string indicates no Version field (TLV) was reported in the most recent CDP message.")
_CdpCacheDeviceId_Type = DisplayString
_CdpCacheDeviceId_Object = MibTableColumn
cdpCacheDeviceId = _CdpCacheDeviceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 6),
    _CdpCacheDeviceId_Type()
)
cdpCacheDeviceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheDeviceId.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheDeviceId.setDescription("The Device-ID string as reported in the most recent CDP message. The zero-length string indicates no Device-ID field (TLV) was reported in the most recent CDP message.")
_CdpCacheDevicePort_Type = DisplayString
_CdpCacheDevicePort_Object = MibTableColumn
cdpCacheDevicePort = _CdpCacheDevicePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 7),
    _CdpCacheDevicePort_Type()
)
cdpCacheDevicePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheDevicePort.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheDevicePort.setDescription("The Port-ID string as reported in the most recent CDP message. This will typically be the value of the ifName object (e.g., 'Ethernet0'). The zero-length string indicates no Port-ID field (TLV) was reported in the most recent CDP message.")
_CdpCachePlatform_Type = DisplayString
_CdpCachePlatform_Object = MibTableColumn
cdpCachePlatform = _CdpCachePlatform_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 8),
    _CdpCachePlatform_Type()
)
cdpCachePlatform.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCachePlatform.setStatus("current")
if mibBuilder.loadTexts:
    cdpCachePlatform.setDescription("The Device's Hardware Platform as reported in the most recent CDP message. The zero-length string indicates that no Platform field (TLV) was reported in the most recent CDP message.")


class _CdpCacheCapabilities_Type(OctetString):
    """Custom type cdpCacheCapabilities based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 4),
    )


_CdpCacheCapabilities_Type.__name__ = "OctetString"
_CdpCacheCapabilities_Object = MibTableColumn
cdpCacheCapabilities = _CdpCacheCapabilities_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 9),
    _CdpCacheCapabilities_Type()
)
cdpCacheCapabilities.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheCapabilities.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheCapabilities.setReference("Cisco Discovery Protocol Specification, 10/19/94.")
if mibBuilder.loadTexts:
    cdpCacheCapabilities.setDescription("The Device's Functional Capabilities as reported in the most recent CDP message. For latest set of specific values, see the latest version of the CDP specification. The zero-length string indicates no Capabilities field (TLV) was reported in the most recent CDP message.")


class _CdpCacheVTPMgmtDomain_Type(DisplayString):
    """Custom type cdpCacheVTPMgmtDomain based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CdpCacheVTPMgmtDomain_Type.__name__ = "DisplayString"
_CdpCacheVTPMgmtDomain_Object = MibTableColumn
cdpCacheVTPMgmtDomain = _CdpCacheVTPMgmtDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 10),
    _CdpCacheVTPMgmtDomain_Type()
)
cdpCacheVTPMgmtDomain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheVTPMgmtDomain.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheVTPMgmtDomain.setReference("managementDomainName in CISCO-VTP-MIB")
if mibBuilder.loadTexts:
    cdpCacheVTPMgmtDomain.setDescription("The VTP Management Domain for the remote device's interface, as reported in the most recently received CDP message. This object is not instantiated if no VTP Management Domain field (TLV) was reported in the most recently received CDP message.")
_CdpCacheNativeVLAN_Type = VlanIndex
_CdpCacheNativeVLAN_Object = MibTableColumn
cdpCacheNativeVLAN = _CdpCacheNativeVLAN_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 11),
    _CdpCacheNativeVLAN_Type()
)
cdpCacheNativeVLAN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheNativeVLAN.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheNativeVLAN.setDescription("The remote device's interface's native VLAN, as reported in the most recent CDP message. The value 0 indicates no native VLAN field (TLV) was reported in the most recent CDP message.")


class _CdpCacheDuplex_Type(Integer32):
    """Custom type cdpCacheDuplex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("halfduplex", 2),
          ("fullduplex", 3))
    )


_CdpCacheDuplex_Type.__name__ = "Integer32"
_CdpCacheDuplex_Object = MibTableColumn
cdpCacheDuplex = _CdpCacheDuplex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 12),
    _CdpCacheDuplex_Type()
)
cdpCacheDuplex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheDuplex.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheDuplex.setDescription("The remote device's interface's duplex mode, as reported in the most recent CDP message. The value unknown(1) indicates no duplex mode field (TLV) was reported in the most recent CDP message.")


class _CdpCacheApplianceID_Type(Unsigned32):
    """Custom type cdpCacheApplianceID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CdpCacheApplianceID_Type.__name__ = "Unsigned32"
_CdpCacheApplianceID_Object = MibTableColumn
cdpCacheApplianceID = _CdpCacheApplianceID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 13),
    _CdpCacheApplianceID_Type()
)
cdpCacheApplianceID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheApplianceID.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheApplianceID.setDescription("The remote device's Appliance ID, as reported in the most recent CDP message. This object is not instantiated if no Appliance VLAN-ID field (TLV) was reported in the most recently received CDP message.")


class _CdpCacheVlanID_Type(Unsigned32):
    """Custom type cdpCacheVlanID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CdpCacheVlanID_Type.__name__ = "Unsigned32"
_CdpCacheVlanID_Object = MibTableColumn
cdpCacheVlanID = _CdpCacheVlanID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 14),
    _CdpCacheVlanID_Type()
)
cdpCacheVlanID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheVlanID.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheVlanID.setDescription("The remote device's VoIP VLAN ID, as reported in the most recent CDP message. This object is not instantiated if no Appliance VLAN-ID field (TLV) was reported in the most recently received CDP message.")
_CdpCachePowerConsumption_Type = Unsigned32
_CdpCachePowerConsumption_Object = MibTableColumn
cdpCachePowerConsumption = _CdpCachePowerConsumption_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 15),
    _CdpCachePowerConsumption_Type()
)
cdpCachePowerConsumption.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCachePowerConsumption.setStatus("current")
if mibBuilder.loadTexts:
    cdpCachePowerConsumption.setUnits("milliwatts")
if mibBuilder.loadTexts:
    cdpCachePowerConsumption.setDescription("The amount of power consumed by remote device, as reported in the most recent CDP message. This object is not instantiated if no Power Consumption field (TLV) was reported in the most recently received CDP message.")
_CdpCacheMTU_Type = Unsigned32
_CdpCacheMTU_Object = MibTableColumn
cdpCacheMTU = _CdpCacheMTU_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 16),
    _CdpCacheMTU_Type()
)
cdpCacheMTU.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheMTU.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheMTU.setDescription("Indicates the size of the largest datagram that can be sent/received by remote device, as reported in the most recent CDP message. This object is not instantiated if no MTU field (TLV) was reported in the most recently received CDP message.")


class _CdpCacheSysName_Type(DisplayString):
    """Custom type cdpCacheSysName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdpCacheSysName_Type.__name__ = "DisplayString"
_CdpCacheSysName_Object = MibTableColumn
cdpCacheSysName = _CdpCacheSysName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 17),
    _CdpCacheSysName_Type()
)
cdpCacheSysName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheSysName.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheSysName.setDescription("Indicates the value of the remote device's sysName MIB object. By convention, it is the device's fully qualified domain name. This object is not instantiated if no sysName field (TLV) was reported in the most recently received CDP message.")
_CdpCacheSysObjectID_Type = ObjectIdentifier
_CdpCacheSysObjectID_Object = MibTableColumn
cdpCacheSysObjectID = _CdpCacheSysObjectID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 18),
    _CdpCacheSysObjectID_Type()
)
cdpCacheSysObjectID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheSysObjectID.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheSysObjectID.setDescription("Indicates the value of the remote device's sysObjectID MIB object. This object is not instantiated if no sysObjectID field (TLV) was reported in the most recently received CDP message.")
_CdpCachePrimaryMgmtAddrType_Type = CiscoNetworkProtocol
_CdpCachePrimaryMgmtAddrType_Object = MibTableColumn
cdpCachePrimaryMgmtAddrType = _CdpCachePrimaryMgmtAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 19),
    _CdpCachePrimaryMgmtAddrType_Type()
)
cdpCachePrimaryMgmtAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCachePrimaryMgmtAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdpCachePrimaryMgmtAddrType.setDescription("An indication of the type of address contained in the corresponding instance of cdpCachePrimaryMgmtAddress.")
_CdpCachePrimaryMgmtAddr_Type = CiscoNetworkAddress
_CdpCachePrimaryMgmtAddr_Object = MibTableColumn
cdpCachePrimaryMgmtAddr = _CdpCachePrimaryMgmtAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 20),
    _CdpCachePrimaryMgmtAddr_Type()
)
cdpCachePrimaryMgmtAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCachePrimaryMgmtAddr.setStatus("current")
if mibBuilder.loadTexts:
    cdpCachePrimaryMgmtAddr.setDescription("This object indicates the (first) network layer address at which the device will accept SNMP messages as reported in the first address in the Management-Address TLV of the most recently received CDP message. If the corresponding instance of cdpCachePrimaryMgmtAddrType has the value 'ip(1)', then this object would be an IP-address. If the remote device is not currently manageable via any network protocol, then it reports the special value of the IPv4 address 0.0.0.0, and that address is recorded in this object. If the most recently received CDP message did not contain the Management-Address TLV, then this object is not instanstiated.")
_CdpCacheSecondaryMgmtAddrType_Type = CiscoNetworkProtocol
_CdpCacheSecondaryMgmtAddrType_Object = MibTableColumn
cdpCacheSecondaryMgmtAddrType = _CdpCacheSecondaryMgmtAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 21),
    _CdpCacheSecondaryMgmtAddrType_Type()
)
cdpCacheSecondaryMgmtAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheSecondaryMgmtAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheSecondaryMgmtAddrType.setDescription("An indication of the type of address contained in the corresponding instance of cdpCacheSecondaryMgmtAddress.")
_CdpCacheSecondaryMgmtAddr_Type = CiscoNetworkAddress
_CdpCacheSecondaryMgmtAddr_Object = MibTableColumn
cdpCacheSecondaryMgmtAddr = _CdpCacheSecondaryMgmtAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 22),
    _CdpCacheSecondaryMgmtAddr_Type()
)
cdpCacheSecondaryMgmtAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheSecondaryMgmtAddr.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheSecondaryMgmtAddr.setDescription("This object indicates the alternate network layer address at which the device will accept SNMP messages as reported in the second address in the Management-Address TLV of the most recently received CDP message. If the corresponding instance of cdpCacheSecondaryMgmtAddrType has the value 'ip(1)', then this object would be an IP-address. If the remote device reports the special value of the IPv4 address 0.0.0.0, that address is recorded in this object. If the most recently received CDP message did not contain the Management-Address TLV, or if that TLV contained only one address, then this object is not instanstiated.")
_CdpCachePhysLocation_Type = DisplayString
_CdpCachePhysLocation_Object = MibTableColumn
cdpCachePhysLocation = _CdpCachePhysLocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 23),
    _CdpCachePhysLocation_Type()
)
cdpCachePhysLocation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCachePhysLocation.setStatus("current")
if mibBuilder.loadTexts:
    cdpCachePhysLocation.setDescription("Indicates the physical location, as reported by the most recent CDP message, of a connector which is on, or physically connected to, the remote device's interface over which the CDP packet is sent. This object is not instantiated if no Physical Location field (TLV) was reported by the most recently received CDP message.")
_CdpCacheLastChange_Type = TimeStamp
_CdpCacheLastChange_Object = MibTableColumn
cdpCacheLastChange = _CdpCacheLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 1, 1, 24),
    _CdpCacheLastChange_Type()
)
cdpCacheLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCacheLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cdpCacheLastChange.setDescription("Indicates the time when this cache entry was last changed. This object is initialised to the current time when the entry gets created and updated to the current time whenever the value of any (other) object instance in the corresponding row is modified.")
_CdpCtAddressTable_Object = MibTable
cdpCtAddressTable = _CdpCtAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cdpCtAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    cdpCtAddressTable.setDescription("The (conceptual) table containing the list of network-layer addresses of a neighbor interface, as reported in the Address TLV of the most recently received CDP message. The first address included in the Address TLV is saved in cdpCacheAddress. This table contains the remainder of the addresses in the Address TLV.")
_CdpCtAddressEntry_Object = MibTableRow
cdpCtAddressEntry = _CdpCtAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 2, 1)
)
cdpCtAddressEntry.setIndexNames(
    (0, "CISCO-CDP-MIB", "cdpCacheIfIndex"),
    (0, "CISCO-CDP-MIB", "cdpCacheDeviceIndex"),
    (0, "CISCO-CDP-MIB", "cdpCtAddressIndex"),
)
if mibBuilder.loadTexts:
    cdpCtAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdpCtAddressEntry.setDescription("An entry (conceptual row) in the cdpCtAddressTable, containing the information on one address received via CDP on one interface from one device. Entries appear when a CDP advertisement is received from a neighbor device, with an Address TLV. Entries disappear when CDP is disabled on the interface, or globally. An entry or entries would also disappear if the most recently received CDP packet contain fewer address entries in the Address TLV, than are currently present in the CDP cache.")


class _CdpCtAddressIndex_Type(Integer32):
    """Custom type cdpCtAddressIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CdpCtAddressIndex_Type.__name__ = "Integer32"
_CdpCtAddressIndex_Object = MibTableColumn
cdpCtAddressIndex = _CdpCtAddressIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 2, 1, 3),
    _CdpCtAddressIndex_Type()
)
cdpCtAddressIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdpCtAddressIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdpCtAddressIndex.setDescription("The index of the address entry for a given cdpCacheIfIndex,cdpCacheDeviceIndex pair. It has the value N-1 for the N-th address in the Address TLV")
_CdpCtAddressType_Type = CiscoNetworkProtocol
_CdpCtAddressType_Object = MibTableColumn
cdpCtAddressType = _CdpCtAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 2, 1, 4),
    _CdpCtAddressType_Type()
)
cdpCtAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCtAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cdpCtAddressType.setDescription("An indication of the type of address contained in the corresponding instance of cdpCtAddress.")
_CdpCtAddress_Type = CiscoNetworkAddress
_CdpCtAddress_Object = MibTableColumn
cdpCtAddress = _CdpCtAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 2, 2, 1, 5),
    _CdpCtAddress_Type()
)
cdpCtAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpCtAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdpCtAddress.setDescription("The N-th network-layer address of the device as reported in the most recent CDP message's Address TLV, where N-1 is given by the value of cdpCtAddressIndex. For example, if the the corresponding instance of cdpCtAddressType had the value 'ip(1)', then this object would be an IPv4-address. NOTE - The 1st address received in the Address TLV is available using cdpCacheAddress")
_CdpGlobal_ObjectIdentity = ObjectIdentity
cdpGlobal = _CdpGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 3)
)


class _CdpGlobalRun_Type(TruthValue):
    """Custom type cdpGlobalRun based on TruthValue"""
    defaultValue = 1


_CdpGlobalRun_Type.__name__ = "TruthValue"
_CdpGlobalRun_Object = MibScalar
cdpGlobalRun = _CdpGlobalRun_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 3, 1),
    _CdpGlobalRun_Type()
)
cdpGlobalRun.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdpGlobalRun.setStatus("current")
if mibBuilder.loadTexts:
    cdpGlobalRun.setDescription("An indication of whether the Cisco Discovery Protocol is currently running. Entries in cdpCacheTable are deleted when CDP is disabled.")


class _CdpGlobalMessageInterval_Type(Integer32):
    """Custom type cdpGlobalMessageInterval based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 254),
    )


_CdpGlobalMessageInterval_Type.__name__ = "Integer32"
_CdpGlobalMessageInterval_Object = MibScalar
cdpGlobalMessageInterval = _CdpGlobalMessageInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 3, 2),
    _CdpGlobalMessageInterval_Type()
)
cdpGlobalMessageInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdpGlobalMessageInterval.setStatus("current")
if mibBuilder.loadTexts:
    cdpGlobalMessageInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cdpGlobalMessageInterval.setDescription("The interval at which CDP messages are to be generated. The default value is 60 seconds.")


class _CdpGlobalHoldTime_Type(Integer32):
    """Custom type cdpGlobalHoldTime based on Integer32"""
    defaultValue = 180

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 255),
    )


_CdpGlobalHoldTime_Type.__name__ = "Integer32"
_CdpGlobalHoldTime_Object = MibScalar
cdpGlobalHoldTime = _CdpGlobalHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 3, 3),
    _CdpGlobalHoldTime_Type()
)
cdpGlobalHoldTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdpGlobalHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    cdpGlobalHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cdpGlobalHoldTime.setDescription("The time for the receiving device holds CDP message. The default value is 180 seconds.")
_CdpGlobalDeviceId_Type = DisplayString
_CdpGlobalDeviceId_Object = MibScalar
cdpGlobalDeviceId = _CdpGlobalDeviceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 3, 4),
    _CdpGlobalDeviceId_Type()
)
cdpGlobalDeviceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpGlobalDeviceId.setStatus("current")
if mibBuilder.loadTexts:
    cdpGlobalDeviceId.setDescription("The device ID advertised by this device. The format of this device id is characterized by the value of cdpGlobalDeviceIdFormat object.")
_CdpGlobalLastChange_Type = TimeStamp
_CdpGlobalLastChange_Object = MibScalar
cdpGlobalLastChange = _CdpGlobalLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 3, 5),
    _CdpGlobalLastChange_Type()
)
cdpGlobalLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpGlobalLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cdpGlobalLastChange.setDescription("Indicates the time when the cache table was last changed. It is the most recent time at which any row was last created, modified or deleted.")


class _CdpGlobalDeviceIdFormatCpb_Type(Bits):
    """Custom type cdpGlobalDeviceIdFormatCpb based on Bits"""
    namedValues = NamedValues(
        *(("serialNumber", 0),
          ("macAddress", 1),
          ("other", 2))
    )

_CdpGlobalDeviceIdFormatCpb_Type.__name__ = "Bits"
_CdpGlobalDeviceIdFormatCpb_Object = MibScalar
cdpGlobalDeviceIdFormatCpb = _CdpGlobalDeviceIdFormatCpb_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 3, 6),
    _CdpGlobalDeviceIdFormatCpb_Type()
)
cdpGlobalDeviceIdFormatCpb.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdpGlobalDeviceIdFormatCpb.setStatus("current")
if mibBuilder.loadTexts:
    cdpGlobalDeviceIdFormatCpb.setDescription("Indicate the Device-Id format capability of the device. serialNumber(0) indicates that the device supports using serial number as the format for its DeviceId. macAddress(1) indicates that the device supports using layer 2 MAC address as the format for its DeviceId. other(2) indicates that the device supports using its platform specific format as the format for its DeviceId.")


class _CdpGlobalDeviceIdFormat_Type(Integer32):
    """Custom type cdpGlobalDeviceIdFormat based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("serialNumber", 1),
          ("macAddress", 2),
          ("other", 3))
    )


_CdpGlobalDeviceIdFormat_Type.__name__ = "Integer32"
_CdpGlobalDeviceIdFormat_Object = MibScalar
cdpGlobalDeviceIdFormat = _CdpGlobalDeviceIdFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 1, 3, 7),
    _CdpGlobalDeviceIdFormat_Type()
)
cdpGlobalDeviceIdFormat.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdpGlobalDeviceIdFormat.setStatus("current")
if mibBuilder.loadTexts:
    cdpGlobalDeviceIdFormat.setDescription("An indication of the format of Device-Id contained in the corresponding instance of cdpGlobalDeviceId. User can only specify the formats that the device is capable of as denoted in cdpGlobalDeviceIdFormatCpb object. serialNumber(1) indicates that the value of cdpGlobalDeviceId object is in the form of an ASCII string contain the device serial number. macAddress(2) indicates that the value of cdpGlobalDeviceId object is in the form of Layer 2 MAC address. other(3) indicates that the value of cdpGlobalDeviceId object is in the form of a platform specific ASCII string contain info that identifies the device. For example: ASCII string contains serialNumber appended/prepened with system name.")
_CiscoCdpMIBConformance_ObjectIdentity = ObjectIdentity
ciscoCdpMIBConformance = _CiscoCdpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2)
)
_CiscoCdpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCdpMIBCompliances = _CiscoCdpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 1)
)
_CiscoCdpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCdpMIBGroups = _CiscoCdpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 2)
)

# Managed Objects groups

ciscoCdpMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 2, 1)
)
ciscoCdpMIBGroup.setObjects(
      *(("CISCO-CDP-MIB", "cdpInterfaceEnable"),
        ("CISCO-CDP-MIB", "cdpInterfaceMessageInterval"),
        ("CISCO-CDP-MIB", "cdpCacheAddressType"),
        ("CISCO-CDP-MIB", "cdpCacheAddress"),
        ("CISCO-CDP-MIB", "cdpCacheVersion"),
        ("CISCO-CDP-MIB", "cdpCacheDeviceId"),
        ("CISCO-CDP-MIB", "cdpCacheDevicePort"),
        ("CISCO-CDP-MIB", "cdpCacheCapabilities"),
        ("CISCO-CDP-MIB", "cdpCachePlatform"))
)
if mibBuilder.loadTexts:
    ciscoCdpMIBGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoCdpMIBGroup.setDescription("A collection of objects for use with the Cisco Discovery Protocol.")

ciscoCdpMIBGroupV11R01 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 2, 2)
)
ciscoCdpMIBGroupV11R01.setObjects(
      *(("CISCO-CDP-MIB", "cdpInterfaceEnable"),
        ("CISCO-CDP-MIB", "cdpInterfaceMessageInterval"),
        ("CISCO-CDP-MIB", "cdpInterfaceGroup"),
        ("CISCO-CDP-MIB", "cdpInterfacePort"),
        ("CISCO-CDP-MIB", "cdpCacheAddressType"),
        ("CISCO-CDP-MIB", "cdpCacheAddress"),
        ("CISCO-CDP-MIB", "cdpCacheVersion"),
        ("CISCO-CDP-MIB", "cdpCacheDeviceId"),
        ("CISCO-CDP-MIB", "cdpCacheDevicePort"),
        ("CISCO-CDP-MIB", "cdpCacheCapabilities"),
        ("CISCO-CDP-MIB", "cdpCachePlatform"))
)
if mibBuilder.loadTexts:
    ciscoCdpMIBGroupV11R01.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoCdpMIBGroupV11R01.setDescription("A collection of objects for use with the Cisco Discovery Protocol.")

ciscoCdpMIBGroupV11R02 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 2, 3)
)
ciscoCdpMIBGroupV11R02.setObjects(
      *(("CISCO-CDP-MIB", "cdpInterfaceEnable"),
        ("CISCO-CDP-MIB", "cdpInterfaceGroup"),
        ("CISCO-CDP-MIB", "cdpInterfacePort"),
        ("CISCO-CDP-MIB", "cdpCacheAddressType"),
        ("CISCO-CDP-MIB", "cdpCacheAddress"),
        ("CISCO-CDP-MIB", "cdpCacheVersion"),
        ("CISCO-CDP-MIB", "cdpCacheDeviceId"),
        ("CISCO-CDP-MIB", "cdpCacheDevicePort"),
        ("CISCO-CDP-MIB", "cdpCacheCapabilities"),
        ("CISCO-CDP-MIB", "cdpCachePlatform"),
        ("CISCO-CDP-MIB", "cdpGlobalRun"),
        ("CISCO-CDP-MIB", "cdpGlobalMessageInterval"),
        ("CISCO-CDP-MIB", "cdpGlobalHoldTime"))
)
if mibBuilder.loadTexts:
    ciscoCdpMIBGroupV11R02.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoCdpMIBGroupV11R02.setDescription("A collection of objects for use with the Cisco Discovery Protocol.")

ciscoCdpMIBGroupV12R02 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 2, 5)
)
ciscoCdpMIBGroupV12R02.setObjects(
      *(("CISCO-CDP-MIB", "cdpInterfaceEnable"),
        ("CISCO-CDP-MIB", "cdpInterfaceGroup"),
        ("CISCO-CDP-MIB", "cdpInterfacePort"),
        ("CISCO-CDP-MIB", "cdpCacheAddressType"),
        ("CISCO-CDP-MIB", "cdpCacheAddress"),
        ("CISCO-CDP-MIB", "cdpCacheVersion"),
        ("CISCO-CDP-MIB", "cdpCacheDeviceId"),
        ("CISCO-CDP-MIB", "cdpCacheDevicePort"),
        ("CISCO-CDP-MIB", "cdpCacheCapabilities"),
        ("CISCO-CDP-MIB", "cdpCachePlatform"),
        ("CISCO-CDP-MIB", "cdpCacheVTPMgmtDomain"),
        ("CISCO-CDP-MIB", "cdpCacheNativeVLAN"),
        ("CISCO-CDP-MIB", "cdpCacheDuplex"),
        ("CISCO-CDP-MIB", "cdpGlobalRun"),
        ("CISCO-CDP-MIB", "cdpGlobalMessageInterval"),
        ("CISCO-CDP-MIB", "cdpGlobalHoldTime"),
        ("CISCO-CDP-MIB", "cdpGlobalDeviceId"))
)
if mibBuilder.loadTexts:
    ciscoCdpMIBGroupV12R02.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoCdpMIBGroupV12R02.setDescription("A collection of objects for use with the Cisco Discovery Protocol.")

ciscoCdpV2MIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 2, 6)
)
ciscoCdpV2MIBGroup.setObjects(
      *(("CISCO-CDP-MIB", "cdpCacheApplianceID"),
        ("CISCO-CDP-MIB", "cdpCacheVlanID"),
        ("CISCO-CDP-MIB", "cdpCachePowerConsumption"),
        ("CISCO-CDP-MIB", "cdpCacheMTU"),
        ("CISCO-CDP-MIB", "cdpCacheSysName"),
        ("CISCO-CDP-MIB", "cdpCacheSysObjectID"),
        ("CISCO-CDP-MIB", "cdpCacheLastChange"),
        ("CISCO-CDP-MIB", "cdpCachePhysLocation"),
        ("CISCO-CDP-MIB", "cdpCachePrimaryMgmtAddrType"),
        ("CISCO-CDP-MIB", "cdpCachePrimaryMgmtAddr"),
        ("CISCO-CDP-MIB", "cdpCacheSecondaryMgmtAddrType"),
        ("CISCO-CDP-MIB", "cdpCacheSecondaryMgmtAddr"),
        ("CISCO-CDP-MIB", "cdpGlobalLastChange"),
        ("CISCO-CDP-MIB", "cdpGlobalDeviceIdFormatCpb"),
        ("CISCO-CDP-MIB", "cdpGlobalDeviceIdFormat"))
)
if mibBuilder.loadTexts:
    ciscoCdpV2MIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdpV2MIBGroup.setDescription("A collection of objects for use with the Cisco Discovery Protocol version 2.")

ciscoCdpV2IfExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 2, 7)
)
ciscoCdpV2IfExtGroup.setObjects(
      *(("CISCO-CDP-MIB", "cdpInterfaceExtendedTrust"),
        ("CISCO-CDP-MIB", "cdpInterfaceCosForUntrustedPort"))
)
if mibBuilder.loadTexts:
    ciscoCdpV2IfExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdpV2IfExtGroup.setDescription("A collection of objects for use with the Cisco Discovery Protocol version 2 to configure the value for Extended Trust TLV and COS for Untrusted Port TLV.")

ciscoCdpCtAddressGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 2, 8)
)
ciscoCdpCtAddressGroup.setObjects(
      *(("CISCO-CDP-MIB", "cdpCtAddressType"),
        ("CISCO-CDP-MIB", "cdpCtAddress"))
)
if mibBuilder.loadTexts:
    ciscoCdpCtAddressGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdpCtAddressGroup.setDescription("A collection of objects for use with the Cisco Discovery Protocol to obtain the addresses from the Address TLV of a received CDP packet.")

ciscoCdpMIBGroupV12R03 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 2, 9)
)
ciscoCdpMIBGroupV12R03.setObjects(
      *(("CISCO-CDP-MIB", "cdpInterfaceEnable"),
        ("CISCO-CDP-MIB", "cdpInterfaceGroup"),
        ("CISCO-CDP-MIB", "cdpInterfacePort"),
        ("CISCO-CDP-MIB", "cdpInterfaceName"),
        ("CISCO-CDP-MIB", "cdpCacheAddressType"),
        ("CISCO-CDP-MIB", "cdpCacheAddress"),
        ("CISCO-CDP-MIB", "cdpCacheVersion"),
        ("CISCO-CDP-MIB", "cdpCacheDeviceId"),
        ("CISCO-CDP-MIB", "cdpCacheDevicePort"),
        ("CISCO-CDP-MIB", "cdpCacheCapabilities"),
        ("CISCO-CDP-MIB", "cdpCachePlatform"),
        ("CISCO-CDP-MIB", "cdpCacheVTPMgmtDomain"),
        ("CISCO-CDP-MIB", "cdpCacheNativeVLAN"),
        ("CISCO-CDP-MIB", "cdpCacheDuplex"),
        ("CISCO-CDP-MIB", "cdpGlobalRun"),
        ("CISCO-CDP-MIB", "cdpGlobalMessageInterval"),
        ("CISCO-CDP-MIB", "cdpGlobalHoldTime"),
        ("CISCO-CDP-MIB", "cdpGlobalDeviceId"))
)
if mibBuilder.loadTexts:
    ciscoCdpMIBGroupV12R03.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdpMIBGroupV12R03.setDescription("A collection of objects for use with the Cisco Discovery Protocol.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCdpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 1, 1)
)
ciscoCdpMIBCompliance.setObjects(
    ("CISCO-CDP-MIB", "ciscoCdpMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoCdpMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoCdpMIBCompliance.setDescription("The compliance statement for the CDP MIB.")

ciscoCdpMIBComplianceV11R01 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 1, 2)
)
ciscoCdpMIBComplianceV11R01.setObjects(
    ("CISCO-CDP-MIB", "ciscoCdpMIBGroupV11R01")
)
if mibBuilder.loadTexts:
    ciscoCdpMIBComplianceV11R01.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoCdpMIBComplianceV11R01.setDescription("The compliance statement for the CDP MIB.")

ciscoCdpMIBComplianceV11R02 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 1, 3)
)
ciscoCdpMIBComplianceV11R02.setObjects(
    ("CISCO-CDP-MIB", "ciscoCdpMIBGroupV11R02")
)
if mibBuilder.loadTexts:
    ciscoCdpMIBComplianceV11R02.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoCdpMIBComplianceV11R02.setDescription("The compliance statement for the CDP MIB.")

ciscoCdpMIBComplianceV12R02 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 1, 4)
)
ciscoCdpMIBComplianceV12R02.setObjects(
    ("CISCO-CDP-MIB", "ciscoCdpMIBGroupV12R02")
)
if mibBuilder.loadTexts:
    ciscoCdpMIBComplianceV12R02.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoCdpMIBComplianceV12R02.setDescription("The compliance statement for the CDP MIB.")

ciscoCdpMIBCompliance5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 1, 5)
)
ciscoCdpMIBCompliance5.setObjects(
    ("CISCO-CDP-MIB", "ciscoCdpMIBGroupV12R02")
)
if mibBuilder.loadTexts:
    ciscoCdpMIBCompliance5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCdpMIBCompliance5.setDescription("The compliance statement for the CDP MIB.")

ciscoCdpMIBComplianceV12R03 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 23, 2, 1, 6)
)
ciscoCdpMIBComplianceV12R03.setObjects(
      *(("CISCO-CDP-MIB", "ciscoCdpMIBGroupV12R03"),
        ("CISCO-CDP-MIB", "ciscoCdpCtAddressGroup"),
        ("CISCO-CDP-MIB", "ciscoCdpV2MIBGroup"),
        ("CISCO-CDP-MIB", "ciscoCdpV2IfExtGroup"))
)
if mibBuilder.loadTexts:
    ciscoCdpMIBComplianceV12R03.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdpMIBComplianceV12R03.setDescription("The compliance statement for the CDP MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CDP-MIB",
    **{"ciscoCdpMIB": ciscoCdpMIB,
       "ciscoCdpMIBObjects": ciscoCdpMIBObjects,
       "cdpInterface": cdpInterface,
       "cdpInterfaceTable": cdpInterfaceTable,
       "cdpInterfaceEntry": cdpInterfaceEntry,
       "cdpInterfaceIfIndex": cdpInterfaceIfIndex,
       "cdpInterfaceEnable": cdpInterfaceEnable,
       "cdpInterfaceMessageInterval": cdpInterfaceMessageInterval,
       "cdpInterfaceGroup": cdpInterfaceGroup,
       "cdpInterfacePort": cdpInterfacePort,
       "cdpInterfaceName": cdpInterfaceName,
       "cdpInterfaceExtTable": cdpInterfaceExtTable,
       "cdpInterfaceExtEntry": cdpInterfaceExtEntry,
       "cdpInterfaceExtendedTrust": cdpInterfaceExtendedTrust,
       "cdpInterfaceCosForUntrustedPort": cdpInterfaceCosForUntrustedPort,
       "cdpCache": cdpCache,
       "cdpCacheTable": cdpCacheTable,
       "cdpCacheEntry": cdpCacheEntry,
       "cdpCacheIfIndex": cdpCacheIfIndex,
       "cdpCacheDeviceIndex": cdpCacheDeviceIndex,
       "cdpCacheAddressType": cdpCacheAddressType,
       "cdpCacheAddress": cdpCacheAddress,
       "cdpCacheVersion": cdpCacheVersion,
       "cdpCacheDeviceId": cdpCacheDeviceId,
       "cdpCacheDevicePort": cdpCacheDevicePort,
       "cdpCachePlatform": cdpCachePlatform,
       "cdpCacheCapabilities": cdpCacheCapabilities,
       "cdpCacheVTPMgmtDomain": cdpCacheVTPMgmtDomain,
       "cdpCacheNativeVLAN": cdpCacheNativeVLAN,
       "cdpCacheDuplex": cdpCacheDuplex,
       "cdpCacheApplianceID": cdpCacheApplianceID,
       "cdpCacheVlanID": cdpCacheVlanID,
       "cdpCachePowerConsumption": cdpCachePowerConsumption,
       "cdpCacheMTU": cdpCacheMTU,
       "cdpCacheSysName": cdpCacheSysName,
       "cdpCacheSysObjectID": cdpCacheSysObjectID,
       "cdpCachePrimaryMgmtAddrType": cdpCachePrimaryMgmtAddrType,
       "cdpCachePrimaryMgmtAddr": cdpCachePrimaryMgmtAddr,
       "cdpCacheSecondaryMgmtAddrType": cdpCacheSecondaryMgmtAddrType,
       "cdpCacheSecondaryMgmtAddr": cdpCacheSecondaryMgmtAddr,
       "cdpCachePhysLocation": cdpCachePhysLocation,
       "cdpCacheLastChange": cdpCacheLastChange,
       "cdpCtAddressTable": cdpCtAddressTable,
       "cdpCtAddressEntry": cdpCtAddressEntry,
       "cdpCtAddressIndex": cdpCtAddressIndex,
       "cdpCtAddressType": cdpCtAddressType,
       "cdpCtAddress": cdpCtAddress,
       "cdpGlobal": cdpGlobal,
       "cdpGlobalRun": cdpGlobalRun,
       "cdpGlobalMessageInterval": cdpGlobalMessageInterval,
       "cdpGlobalHoldTime": cdpGlobalHoldTime,
       "cdpGlobalDeviceId": cdpGlobalDeviceId,
       "cdpGlobalLastChange": cdpGlobalLastChange,
       "cdpGlobalDeviceIdFormatCpb": cdpGlobalDeviceIdFormatCpb,
       "cdpGlobalDeviceIdFormat": cdpGlobalDeviceIdFormat,
       "ciscoCdpMIBConformance": ciscoCdpMIBConformance,
       "ciscoCdpMIBCompliances": ciscoCdpMIBCompliances,
       "ciscoCdpMIBCompliance": ciscoCdpMIBCompliance,
       "ciscoCdpMIBComplianceV11R01": ciscoCdpMIBComplianceV11R01,
       "ciscoCdpMIBComplianceV11R02": ciscoCdpMIBComplianceV11R02,
       "ciscoCdpMIBComplianceV12R02": ciscoCdpMIBComplianceV12R02,
       "ciscoCdpMIBCompliance5": ciscoCdpMIBCompliance5,
       "ciscoCdpMIBComplianceV12R03": ciscoCdpMIBComplianceV12R03,
       "ciscoCdpMIBGroups": ciscoCdpMIBGroups,
       "ciscoCdpMIBGroup": ciscoCdpMIBGroup,
       "ciscoCdpMIBGroupV11R01": ciscoCdpMIBGroupV11R01,
       "ciscoCdpMIBGroupV11R02": ciscoCdpMIBGroupV11R02,
       "ciscoCdpMIBGroupV12R02": ciscoCdpMIBGroupV12R02,
       "ciscoCdpV2MIBGroup": ciscoCdpV2MIBGroup,
       "ciscoCdpV2IfExtGroup": ciscoCdpV2IfExtGroup,
       "ciscoCdpCtAddressGroup": ciscoCdpCtAddressGroup,
       "ciscoCdpMIBGroupV12R03": ciscoCdpMIBGroupV12R03}
)
