# SNMP MIB module (CISCO-DNS-CLIENT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DNS-CLIENT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:12:22 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoDNSClientMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 436)
)
if mibBuilder.loadTexts:
    ciscoDNSClientMIB.setRevisions(
        ("2004-09-09 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoDNSClientMIB.setLastUpdated("200409090000Z")
if mibBuilder.loadTexts:
    ciscoDNSClientMIB.setOrganization("Cisco Systems Inc. ")
if mibBuilder.loadTexts:
    ciscoDNSClientMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoDNSClientMIB.setDescription("The MIB module for entities implementing the client side of the Domain Name System (DNS) protocol.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoDNSClientMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoDNSClientMIBNotifs = _CiscoDNSClientMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 0)
)
_CiscoDNSClientMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDNSClientMIBObjects = _CiscoDNSClientMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1)
)
_CdcConfigGroup_ObjectIdentity = ObjectIdentity
cdcConfigGroup = _CdcConfigGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1)
)


class _CdcDNSConfigEnable_Type(Integer32):
    """Custom type cdcDNSConfigEnable based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CdcDNSConfigEnable_Type.__name__ = "Integer32"
_CdcDNSConfigEnable_Object = MibScalar
cdcDNSConfigEnable = _CdcDNSConfigEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 1),
    _CdcDNSConfigEnable_Type()
)
cdcDNSConfigEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdcDNSConfigEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdcDNSConfigEnable.setDescription("This object indicates whether the DNS configuration is enabled or disabled in the local system.")


class _CdcNoOfDNSServerConfig_Type(Unsigned32):
    """Custom type cdcNoOfDNSServerConfig based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 64),
    )


_CdcNoOfDNSServerConfig_Type.__name__ = "Unsigned32"
_CdcNoOfDNSServerConfig_Object = MibScalar
cdcNoOfDNSServerConfig = _CdcNoOfDNSServerConfig_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 2),
    _CdcNoOfDNSServerConfig_Type()
)
cdcNoOfDNSServerConfig.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdcNoOfDNSServerConfig.setStatus("current")
if mibBuilder.loadTexts:
    cdcNoOfDNSServerConfig.setDescription("This object represents the current number of entries in the 'cdcDNSServerTable'. Indicates the number of DNS Server entries that are configured in the system.")


class _CdcDNSServerNextAvailIndex_Type(Unsigned32):
    """Custom type cdcDNSServerNextAvailIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CdcDNSServerNextAvailIndex_Type.__name__ = "Unsigned32"
_CdcDNSServerNextAvailIndex_Object = MibScalar
cdcDNSServerNextAvailIndex = _CdcDNSServerNextAvailIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 3),
    _CdcDNSServerNextAvailIndex_Type()
)
cdcDNSServerNextAvailIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdcDNSServerNextAvailIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdcDNSServerNextAvailIndex.setDescription("This object contains the next available value for the object 'cdcDNSServerIndex'. If all values are exhausted, then this object will contain a 0 value. A management application should read this object, get the (non-zero) value and use same for creating an entry in the 'cdcDNSServerTable'. If two network management applications read this object at the same time and try to create an entry in the 'cdcDNSServerTable', only one of them will succeed. The network management application which failed, will need to re-read this object and try the SET again.")
_CdcDNSServerTable_Object = MibTable
cdcDNSServerTable = _CdcDNSServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cdcDNSServerTable.setStatus("current")
if mibBuilder.loadTexts:
    cdcDNSServerTable.setDescription("This table contains information about the Domain Name System (DNS) Server configurations in the system. When the DNS configuration is disabled in the system, i.e., 'cdcDNSConfigEnable' object is set to 'disabled', all entries of this table will be removed automatically. The index of this table is not persistent upon system reboot.")
_CdcDNSServerEntry_Object = MibTableRow
cdcDNSServerEntry = _CdcDNSServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 4, 1)
)
cdcDNSServerEntry.setIndexNames(
    (0, "CISCO-DNS-CLIENT-MIB", "cdcDNSServerIndex"),
)
if mibBuilder.loadTexts:
    cdcDNSServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdcDNSServerEntry.setDescription("An Entry representing the information about a DNS Server configuration. The entries are contacted in turn by the system for DNS services. The first entry in this table will be contacted first, and so on.")


class _CdcDNSServerIndex_Type(Unsigned32):
    """Custom type cdcDNSServerIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CdcDNSServerIndex_Type.__name__ = "Unsigned32"
_CdcDNSServerIndex_Object = MibTableColumn
cdcDNSServerIndex = _CdcDNSServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 4, 1, 1),
    _CdcDNSServerIndex_Type()
)
cdcDNSServerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdcDNSServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdcDNSServerIndex.setDescription("This object represents the index corresponding to the particular DNS Server configuration in the system. For creation of new entry, the value of this object should be same as that of the value of 'cdcDNSServerNextAvailIndex' object. If this is not the case, then the entry creation will fail.")


class _CdcDNSServerAddrType_Type(InetAddressType):
    """Custom type cdcDNSServerAddrType based on InetAddressType"""
    defaultValue = 1


_CdcDNSServerAddrType_Type.__name__ = "InetAddressType"
_CdcDNSServerAddrType_Object = MibTableColumn
cdcDNSServerAddrType = _CdcDNSServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 4, 1, 2),
    _CdcDNSServerAddrType_Type()
)
cdcDNSServerAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDNSServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdcDNSServerAddrType.setDescription("This object represents the Inet Address type of the 'cdcDNSServerAddr' object. An attempt to modify this object will fail with an 'inconsistentValue' error, if the value of the corresponding instance of 'cdcDNSServerStatus' object is active(1).")
_CdcDNSServerAddr_Type = InetAddress
_CdcDNSServerAddr_Object = MibTableColumn
cdcDNSServerAddr = _CdcDNSServerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 4, 1, 3),
    _CdcDNSServerAddr_Type()
)
cdcDNSServerAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDNSServerAddr.setStatus("current")
if mibBuilder.loadTexts:
    cdcDNSServerAddr.setDescription("This object represents the address of the DNS Server. This object is a mandatory object for row creation. An attempt to modify this object will fail with an 'inconsistentValue' error, if the value of the corresponding instance of 'cdcDNSServerStatus' object is active(1).")
_CdcDNSServerStatus_Type = RowStatus
_CdcDNSServerStatus_Object = MibTableColumn
cdcDNSServerStatus = _CdcDNSServerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 4, 1, 4),
    _CdcDNSServerStatus_Type()
)
cdcDNSServerStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDNSServerStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdcDNSServerStatus.setDescription("The Status of this row.")


class _CdcDefaultDNSDomainName_Type(SnmpAdminString):
    """Custom type cdcDefaultDNSDomainName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 80),
    )


_CdcDefaultDNSDomainName_Type.__name__ = "SnmpAdminString"
_CdcDefaultDNSDomainName_Object = MibScalar
cdcDefaultDNSDomainName = _CdcDefaultDNSDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 5),
    _CdcDefaultDNSDomainName_Type()
)
cdcDefaultDNSDomainName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdcDefaultDNSDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cdcDefaultDNSDomainName.setDescription("This object represents the Default DNS domain name of the system. When this object is set to a non empty string value, the domain name part of the fully qualified name represented by the 'sysName' object is updated by the value of this object. When there is no entry in the 'cdcDNSDomainNameTable', the value of this object is used for the domain name configuration of the system. When there is an entry in the 'cdcDNSDomainNameTable', the value of this object is not used.")
_CdcDNSDomainNameTable_Object = MibTable
cdcDNSDomainNameTable = _CdcDNSDomainNameTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 6)
)
if mibBuilder.loadTexts:
    cdcDNSDomainNameTable.setStatus("current")
if mibBuilder.loadTexts:
    cdcDNSDomainNameTable.setDescription("This table contains the list of DNS Domain Names defined for the system. Each domain name to be tried in turn, for the domain name configuration of the system.")
_CdcDNSDomainNameEntry_Object = MibTableRow
cdcDNSDomainNameEntry = _CdcDNSDomainNameEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 6, 1)
)
cdcDNSDomainNameEntry.setIndexNames(
    (0, "CISCO-DNS-CLIENT-MIB", "cdcDNSDomainNameIndex"),
)
if mibBuilder.loadTexts:
    cdcDNSDomainNameEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdcDNSDomainNameEntry.setDescription("An entry (conceptual row) in the 'cdcDNSDomainNameTable'. Each row represents a DNS Domain name defined for the system.")


class _CdcDNSDomainNameIndex_Type(Unsigned32):
    """Custom type cdcDNSDomainNameIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_CdcDNSDomainNameIndex_Type.__name__ = "Unsigned32"
_CdcDNSDomainNameIndex_Object = MibTableColumn
cdcDNSDomainNameIndex = _CdcDNSDomainNameIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 6, 1, 1),
    _CdcDNSDomainNameIndex_Type()
)
cdcDNSDomainNameIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdcDNSDomainNameIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdcDNSDomainNameIndex.setDescription("An arbitrary integer value, greater than zero, which uniquely identifies a DNS Domain Name defined for the system.")


class _CdcDNSDomainName_Type(SnmpAdminString):
    """Custom type cdcDNSDomainName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CdcDNSDomainName_Type.__name__ = "SnmpAdminString"
_CdcDNSDomainName_Object = MibTableColumn
cdcDNSDomainName = _CdcDNSDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 6, 1, 2),
    _CdcDNSDomainName_Type()
)
cdcDNSDomainName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDNSDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cdcDNSDomainName.setDescription("This object represents a DNS Domain Name defined for the system. When this object is set to a non empty string value, the domain name part of the fully qualified name represented by the 'sysName' object is updated by the value of this object. This object is a mandatory object for row creation. An attempt to modify this object will fail with an 'inconsistentValue' error, if the value of the corresponding instance of 'cdcDNSDomainNameStatus' object is active(1).")
_CdcDNSDomainNameStatus_Type = RowStatus
_CdcDNSDomainNameStatus_Object = MibTableColumn
cdcDNSDomainNameStatus = _CdcDNSDomainNameStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 1, 1, 6, 1, 3),
    _CdcDNSDomainNameStatus_Type()
)
cdcDNSDomainNameStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDNSDomainNameStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdcDNSDomainNameStatus.setDescription("The status of this conceptual row. Once value of this object is set to 'active', the associated entry can not be modified except destroyed by setting this object to destroy(6).")
_CiscoDNSClientMIBConformance_ObjectIdentity = ObjectIdentity
ciscoDNSClientMIBConformance = _CiscoDNSClientMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 2)
)
_CiscoDNSClientMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDNSClientMIBCompliances = _CiscoDNSClientMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 2, 1)
)
_CiscoDNSClientMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDNSClientMIBGroups = _CiscoDNSClientMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 2, 2)
)

# Managed Objects groups

ciscoDNSServerConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 2, 2, 1)
)
ciscoDNSServerConfigGroup.setObjects(
      *(("CISCO-DNS-CLIENT-MIB", "cdcDNSConfigEnable"),
        ("CISCO-DNS-CLIENT-MIB", "cdcNoOfDNSServerConfig"),
        ("CISCO-DNS-CLIENT-MIB", "cdcDNSServerNextAvailIndex"),
        ("CISCO-DNS-CLIENT-MIB", "cdcDNSServerAddrType"),
        ("CISCO-DNS-CLIENT-MIB", "cdcDNSServerAddr"),
        ("CISCO-DNS-CLIENT-MIB", "cdcDNSServerStatus"))
)
if mibBuilder.loadTexts:
    ciscoDNSServerConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDNSServerConfigGroup.setDescription("A collection of objects for DNS Server address Configuration.")

ciscoDNSDomainNameConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 2, 2, 2)
)
ciscoDNSDomainNameConfigGroup.setObjects(
      *(("CISCO-DNS-CLIENT-MIB", "cdcDefaultDNSDomainName"),
        ("CISCO-DNS-CLIENT-MIB", "cdcDNSDomainName"),
        ("CISCO-DNS-CLIENT-MIB", "cdcDNSDomainNameStatus"))
)
if mibBuilder.loadTexts:
    ciscoDNSDomainNameConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDNSDomainNameConfigGroup.setDescription("A collection of objects for DNS Domain Name Configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoDNSClientMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 436, 2, 1, 1)
)
ciscoDNSClientMIBCompliance.setObjects(
      *(("CISCO-DNS-CLIENT-MIB", "ciscoDNSServerConfigGroup"),
        ("CISCO-DNS-CLIENT-MIB", "ciscoDNSDomainNameConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoDNSClientMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDNSClientMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-DNS-CLIENT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DNS-CLIENT-MIB",
    **{"ciscoDNSClientMIB": ciscoDNSClientMIB,
       "ciscoDNSClientMIBNotifs": ciscoDNSClientMIBNotifs,
       "ciscoDNSClientMIBObjects": ciscoDNSClientMIBObjects,
       "cdcConfigGroup": cdcConfigGroup,
       "cdcDNSConfigEnable": cdcDNSConfigEnable,
       "cdcNoOfDNSServerConfig": cdcNoOfDNSServerConfig,
       "cdcDNSServerNextAvailIndex": cdcDNSServerNextAvailIndex,
       "cdcDNSServerTable": cdcDNSServerTable,
       "cdcDNSServerEntry": cdcDNSServerEntry,
       "cdcDNSServerIndex": cdcDNSServerIndex,
       "cdcDNSServerAddrType": cdcDNSServerAddrType,
       "cdcDNSServerAddr": cdcDNSServerAddr,
       "cdcDNSServerStatus": cdcDNSServerStatus,
       "cdcDefaultDNSDomainName": cdcDefaultDNSDomainName,
       "cdcDNSDomainNameTable": cdcDNSDomainNameTable,
       "cdcDNSDomainNameEntry": cdcDNSDomainNameEntry,
       "cdcDNSDomainNameIndex": cdcDNSDomainNameIndex,
       "cdcDNSDomainName": cdcDNSDomainName,
       "cdcDNSDomainNameStatus": cdcDNSDomainNameStatus,
       "ciscoDNSClientMIBConformance": ciscoDNSClientMIBConformance,
       "ciscoDNSClientMIBCompliances": ciscoDNSClientMIBCompliances,
       "ciscoDNSClientMIBCompliance": ciscoDNSClientMIBCompliance,
       "ciscoDNSClientMIBGroups": ciscoDNSClientMIBGroups,
       "ciscoDNSServerConfigGroup": ciscoDNSServerConfigGroup,
       "ciscoDNSDomainNameConfigGroup": ciscoDNSDomainNameConfigGroup}
)
