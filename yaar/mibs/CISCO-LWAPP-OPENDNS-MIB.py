# SNMP MIB module (CISCO-LWAPP-OPENDNS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-OPENDNS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:46:53 2026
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

(cLWlanIndex,) = mibBuilder.importSymbols(
    "CISCO-LWAPP-WLAN-MIB",
    "cLWlanIndex")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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

ciscoLwappOpendnsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 837)
)
if mibBuilder.loadTexts:
    ciscoLwappOpendnsMIB.setRevisions(
        ("2018-07-03 00:00",
         "2017-02-10 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLwappOpendnsMIB.setLastUpdated("201807030000Z")
if mibBuilder.loadTexts:
    ciscoLwappOpendnsMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappOpendnsMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-wnbu-snmp@cisco.com ")
if mibBuilder.loadTexts:
    ciscoLwappOpendnsMIB.setDescription("This MIB is intended to be implemented on all those devices operating as Central Controllers (CC) that terminate the Light Weight Access Point Protocol tunnel from Light-weight LWAPP Access Points. This MIB provides configuration and status information about the OPENDNS on the controller. Particularly this mib covers the OPENDNS for the wireless controllers. OpenDNS provides cloud based security service by inspecting DNS query. It can filter the fully qualified domain name(FQDN) from the DNS query and provide customized policy for the security administrator to allow or deny traffic towards the FQDN. ISR4K platform can act as a DNS forwarder on network edge, the router can transparently intercept the DNS traffic and forward DNS queries to the OpenDNS cloud. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends it to the controller to which it is logically connected to. Central Controller ( CC ) The central entity that terminates the LWAPP protocol tunnel from the LWAPP APs. Throughout this MIB, this entity also referred to as 'controller'. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the controllers.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappOpendnsMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappOpendnsMIBNotifs = _CiscoLwappOpendnsMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 0)
)
_CiscoLwappOpendnsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappOpendnsMIBObjects = _CiscoLwappOpendnsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1)
)
_CiscoLwappOpendnsTag_ObjectIdentity = ObjectIdentity
ciscoLwappOpendnsTag = _CiscoLwappOpendnsTag_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 1)
)
_ClaOpendnsProfileTable_Object = MibTable
claOpendnsProfileTable = _ClaOpendnsProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 1, 1)
)
if mibBuilder.loadTexts:
    claOpendnsProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsProfileTable.setDescription(" This table represents the information about Opendns profiles.")
_ClaOpendnsProfileEntry_Object = MibTableRow
claOpendnsProfileEntry = _ClaOpendnsProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 1, 1, 1)
)
claOpendnsProfileEntry.setIndexNames(
    (0, "CISCO-LWAPP-OPENDNS-MIB", "claOpendnsProfileName"),
)
if mibBuilder.loadTexts:
    claOpendnsProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsProfileEntry.setDescription("An entry containing the configuration attributes Opendns Feature")
_ClaOpendnsProfileName_Type = SnmpAdminString
_ClaOpendnsProfileName_Object = MibTableColumn
claOpendnsProfileName = _ClaOpendnsProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 1, 1, 1, 1),
    _ClaOpendnsProfileName_Type()
)
claOpendnsProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    claOpendnsProfileName.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsProfileName.setDescription("This object represents the OpenDNS profile name.")
_ClaOpendnsProfileRowStatus_Type = RowStatus
_ClaOpendnsProfileRowStatus_Object = MibTableColumn
claOpendnsProfileRowStatus = _ClaOpendnsProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 1, 1, 1, 2),
    _ClaOpendnsProfileRowStatus_Type()
)
claOpendnsProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    claOpendnsProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsProfileRowStatus.setDescription("This object represents status column for this row and used to create, modify and delete specific instances of rows in this table. This table supports modification of writable objects when the RowStatus is 'active'. The following objects are mandatory for successful creation of an entry: claOpendnsProfileName.")


class _ClaOpendnsProfileStatus_Type(Integer32):
    """Custom type claOpendnsProfileStatus based on Integer32"""
    defaultValue = 1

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
        *(("notInuse", 1),
          ("inProgress", 2),
          ("success", 3),
          ("failed", 4),
          ("inuse", 5))
    )


_ClaOpendnsProfileStatus_Type.__name__ = "Integer32"
_ClaOpendnsProfileStatus_Object = MibTableColumn
claOpendnsProfileStatus = _ClaOpendnsProfileStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 1, 1, 1, 3),
    _ClaOpendnsProfileStatus_Type()
)
claOpendnsProfileStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    claOpendnsProfileStatus.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsProfileStatus.setDescription("This object represents the Profile registration status with opendns server. notInuse indicates that the Profile is not in used state. inProgress indicates that the Profile is in the process of registering with opendns server. success indicates that the Profile registered successfully. failed indicates that the Profile registration failed. inuse indicate that the Profile is in Used state.")
_ClaOpendnsProfileIdentity_Type = SnmpAdminString
_ClaOpendnsProfileIdentity_Object = MibTableColumn
claOpendnsProfileIdentity = _ClaOpendnsProfileIdentity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 1, 1, 1, 4),
    _ClaOpendnsProfileIdentity_Type()
)
claOpendnsProfileIdentity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    claOpendnsProfileIdentity.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsProfileIdentity.setDescription("This object represents the Identity of the profile in the Opendns Dashboard")
_ClaOpendnsWlanTable_Object = MibTable
claOpendnsWlanTable = _ClaOpendnsWlanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 1, 2)
)
if mibBuilder.loadTexts:
    claOpendnsWlanTable.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsWlanTable.setDescription("This table represents the generic Opendns configuration for a particular WLAN in a controller.")
_ClaOpendnsWlanEntry_Object = MibTableRow
claOpendnsWlanEntry = _ClaOpendnsWlanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 1, 2, 1)
)
claOpendnsWlanEntry.setIndexNames(
    (0, "CISCO-LWAPP-WLAN-MIB", "cLWlanIndex"),
)
if mibBuilder.loadTexts:
    claOpendnsWlanEntry.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsWlanEntry.setDescription("Each entry in this table represents the generic Opendns configuration for a WLAN.")


class _ClaOpendnsWlanProfileName_Type(SnmpAdminString):
    """Custom type claOpendnsWlanProfileName based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClaOpendnsWlanProfileName_Type.__name__ = "SnmpAdminString"
_ClaOpendnsWlanProfileName_Object = MibTableColumn
claOpendnsWlanProfileName = _ClaOpendnsWlanProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 1, 2, 1, 1),
    _ClaOpendnsWlanProfileName_Type()
)
claOpendnsWlanProfileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    claOpendnsWlanProfileName.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsWlanProfileName.setDescription("This object indicates the Opendns Mapped profile associated to this WLAN.")


class _ClaOpendnsWlanMode_Type(Integer32):
    """Custom type claOpendnsWlanMode based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ignore", 1),
          ("force", 2),
          ("copy", 3))
    )


_ClaOpendnsWlanMode_Type.__name__ = "Integer32"
_ClaOpendnsWlanMode_Object = MibTableColumn
claOpendnsWlanMode = _ClaOpendnsWlanMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 1, 2, 1, 2),
    _ClaOpendnsWlanMode_Type()
)
claOpendnsWlanMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    claOpendnsWlanMode.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsWlanMode.setDescription("This object specifies the Opendns Mode associated to this particular WLAN. ignore mode indicates the normal dns will be used. copy mode indicates the stats will be copied from opendns. force mode indicates that opendns server will be forced to use.")


class _ClaOpendnsWlanProfileStatus_Type(TruthValue):
    """Custom type claOpendnsWlanProfileStatus based on TruthValue"""
    defaultValue = 2


_ClaOpendnsWlanProfileStatus_Type.__name__ = "TruthValue"
_ClaOpendnsWlanProfileStatus_Object = MibTableColumn
claOpendnsWlanProfileStatus = _ClaOpendnsWlanProfileStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 1, 2, 1, 3),
    _ClaOpendnsWlanProfileStatus_Type()
)
claOpendnsWlanProfileStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    claOpendnsWlanProfileStatus.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsWlanProfileStatus.setDescription("This object represents the Opendns status of wlan. A value of 'true' indicates that Opendns feature will be turned on for the wlan. A value of 'false' indicates that Opendns feature will be turned off for the wlan.")


class _ClaOpendnsWlanDhcpOpt6_Type(TruthValue):
    """Custom type claOpendnsWlanDhcpOpt6 based on TruthValue"""
    defaultValue = 1


_ClaOpendnsWlanDhcpOpt6_Type.__name__ = "TruthValue"
_ClaOpendnsWlanDhcpOpt6_Object = MibTableColumn
claOpendnsWlanDhcpOpt6 = _ClaOpendnsWlanDhcpOpt6_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 1, 2, 1, 4),
    _ClaOpendnsWlanDhcpOpt6_Type()
)
claOpendnsWlanDhcpOpt6.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    claOpendnsWlanDhcpOpt6.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsWlanDhcpOpt6.setDescription("This object represents the Opendns dhcp option 6 status of a WLAN. A value of 'true' indicates that Opendns dhcp option 6 is enabled for the WLAN. A value of 'false' indicates that Opendns dhcp option 6 is disabled for the WLAN.")
_CiscoLwappOpendnsConfig_ObjectIdentity = ObjectIdentity
ciscoLwappOpendnsConfig = _CiscoLwappOpendnsConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 2)
)


class _ClaOpendnsEnable_Type(TruthValue):
    """Custom type claOpendnsEnable based on TruthValue"""
    defaultValue = 2


_ClaOpendnsEnable_Type.__name__ = "TruthValue"
_ClaOpendnsEnable_Object = MibScalar
claOpendnsEnable = _ClaOpendnsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 2, 1),
    _ClaOpendnsEnable_Type()
)
claOpendnsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    claOpendnsEnable.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsEnable.setDescription("This object represents the OpenDNS status of the controller. A value of 'true' indicates that Opendns Feature will be turned on. A value of 'false' indicates that Opendns Feature will be turned off.")


class _ClaOpendnsForceEnable_Type(TruthValue):
    """Custom type claOpendnsForceEnable based on TruthValue"""
    defaultValue = 2


_ClaOpendnsForceEnable_Type.__name__ = "TruthValue"
_ClaOpendnsForceEnable_Object = MibScalar
claOpendnsForceEnable = _ClaOpendnsForceEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 2, 2),
    _ClaOpendnsForceEnable_Type()
)
claOpendnsForceEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    claOpendnsForceEnable.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsForceEnable.setDescription("This object represents the OpenDNS status of the controller. A value of 'true' indicates that Opendns will be the default DNS. A value of 'false' indicates that Opendns will not be the default DNS..")


class _ClaOpendnsApiToken_Type(SnmpAdminString):
    """Custom type claOpendnsApiToken based on SnmpAdminString"""
    defaultValue = OctetString("")


_ClaOpendnsApiToken_Type.__name__ = "SnmpAdminString"
_ClaOpendnsApiToken_Object = MibScalar
claOpendnsApiToken = _ClaOpendnsApiToken_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 1, 2, 3),
    _ClaOpendnsApiToken_Type()
)
claOpendnsApiToken.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    claOpendnsApiToken.setStatus("current")
if mibBuilder.loadTexts:
    claOpendnsApiToken.setDescription("This object specifies the Api-Token for Opendns cloud server.")
_CiscoLwappOpendnsMIBConform_ObjectIdentity = ObjectIdentity
ciscoLwappOpendnsMIBConform = _CiscoLwappOpendnsMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 2)
)
_CiscoLwappOpendnsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappOpendnsMIBCompliances = _CiscoLwappOpendnsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 2, 1)
)
_CiscoLwappOpendnsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLwappOpendnsMIBGroups = _CiscoLwappOpendnsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 2, 2)
)

# Managed Objects groups

ciscoLwappOpendnsTagGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 2, 2, 1)
)
ciscoLwappOpendnsTagGroup.setObjects(
      *(("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsProfileRowStatus"),
        ("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsWlanProfileName"),
        ("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsWlanMode"),
        ("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsWlanProfileStatus"),
        ("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsProfileStatus"),
        ("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsProfileIdentity"))
)
if mibBuilder.loadTexts:
    ciscoLwappOpendnsTagGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoLwappOpendnsTagGroup.setDescription("This collection of objects represents the information about the general attributes of Opendns.")

ciscoLwappOpendnsConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 2, 2, 2)
)
ciscoLwappOpendnsConfigGroup.setObjects(
      *(("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsEnable"),
        ("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsForceEnable"),
        ("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsApiToken"))
)
if mibBuilder.loadTexts:
    ciscoLwappOpendnsConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappOpendnsConfigGroup.setDescription("This collection of objects represents the information about the general attributes of Opendns.")

ciscoLwappOpendnsTagGroupVer2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 2, 2, 3)
)
ciscoLwappOpendnsTagGroupVer2.setObjects(
      *(("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsProfileRowStatus"),
        ("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsWlanProfileName"),
        ("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsWlanMode"),
        ("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsWlanProfileStatus"),
        ("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsProfileStatus"),
        ("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsProfileIdentity"),
        ("CISCO-LWAPP-OPENDNS-MIB", "claOpendnsWlanDhcpOpt6"))
)
if mibBuilder.loadTexts:
    ciscoLwappOpendnsTagGroupVer2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappOpendnsTagGroupVer2.setDescription("This collection of objects represents the information about the general attributes of Opendns.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappOpendnsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 2, 1, 1)
)
ciscoLwappOpendnsMIBCompliance.setObjects(
    ("CISCO-LWAPP-OPENDNS-MIB", "ciscoLwappOpendnsTagGroup")
)
if mibBuilder.loadTexts:
    ciscoLwappOpendnsMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappOpendnsMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappOpendnsMIB module.")

ciscoLwappOpendnsMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 2, 1, 2)
)
ciscoLwappOpendnsMIBComplianceRev1.setObjects(
      *(("CISCO-LWAPP-OPENDNS-MIB", "ciscoLwappOpendnsTagGroup"),
        ("CISCO-LWAPP-OPENDNS-MIB", "ciscoLwappOpendnsConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappOpendnsMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappOpendnsMIBComplianceRev1.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappOpendnsMIB module.")

ciscoLwappOpendnsMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 837, 2, 1, 3)
)
ciscoLwappOpendnsMIBComplianceRev2.setObjects(
      *(("CISCO-LWAPP-OPENDNS-MIB", "ciscoLwappOpendnsTagGroup"),
        ("CISCO-LWAPP-OPENDNS-MIB", "ciscoLwappOpendnsConfigGroup"),
        ("CISCO-LWAPP-OPENDNS-MIB", "ciscoLwappOpendnsTagGroupVer2"))
)
if mibBuilder.loadTexts:
    ciscoLwappOpendnsMIBComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappOpendnsMIBComplianceRev2.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappOpendnsMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-OPENDNS-MIB",
    **{"ciscoLwappOpendnsMIB": ciscoLwappOpendnsMIB,
       "ciscoLwappOpendnsMIBNotifs": ciscoLwappOpendnsMIBNotifs,
       "ciscoLwappOpendnsMIBObjects": ciscoLwappOpendnsMIBObjects,
       "ciscoLwappOpendnsTag": ciscoLwappOpendnsTag,
       "claOpendnsProfileTable": claOpendnsProfileTable,
       "claOpendnsProfileEntry": claOpendnsProfileEntry,
       "claOpendnsProfileName": claOpendnsProfileName,
       "claOpendnsProfileRowStatus": claOpendnsProfileRowStatus,
       "claOpendnsProfileStatus": claOpendnsProfileStatus,
       "claOpendnsProfileIdentity": claOpendnsProfileIdentity,
       "claOpendnsWlanTable": claOpendnsWlanTable,
       "claOpendnsWlanEntry": claOpendnsWlanEntry,
       "claOpendnsWlanProfileName": claOpendnsWlanProfileName,
       "claOpendnsWlanMode": claOpendnsWlanMode,
       "claOpendnsWlanProfileStatus": claOpendnsWlanProfileStatus,
       "claOpendnsWlanDhcpOpt6": claOpendnsWlanDhcpOpt6,
       "ciscoLwappOpendnsConfig": ciscoLwappOpendnsConfig,
       "claOpendnsEnable": claOpendnsEnable,
       "claOpendnsForceEnable": claOpendnsForceEnable,
       "claOpendnsApiToken": claOpendnsApiToken,
       "ciscoLwappOpendnsMIBConform": ciscoLwappOpendnsMIBConform,
       "ciscoLwappOpendnsMIBCompliances": ciscoLwappOpendnsMIBCompliances,
       "ciscoLwappOpendnsMIBCompliance": ciscoLwappOpendnsMIBCompliance,
       "ciscoLwappOpendnsMIBComplianceRev1": ciscoLwappOpendnsMIBComplianceRev1,
       "ciscoLwappOpendnsMIBComplianceRev2": ciscoLwappOpendnsMIBComplianceRev2,
       "ciscoLwappOpendnsMIBGroups": ciscoLwappOpendnsMIBGroups,
       "ciscoLwappOpendnsTagGroup": ciscoLwappOpendnsTagGroup,
       "ciscoLwappOpendnsConfigGroup": ciscoLwappOpendnsConfigGroup,
       "ciscoLwappOpendnsTagGroupVer2": ciscoLwappOpendnsTagGroupVer2}
)
