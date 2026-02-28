# SNMP MIB module (CISCO-VMPS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VMPS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:14:53 2026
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
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoVmpsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 53)
)
if mibBuilder.loadTexts:
    ciscoVmpsMIB.setRevisions(
        ("2004-01-20 00:00",
         "2003-10-16 10:00",
         "2002-06-19 10:00",
         "2002-04-04 10:00",
         "2001-01-30 13:04")
    )
if mibBuilder.loadTexts:
    ciscoVmpsMIB.setLastUpdated("200401200000Z")
if mibBuilder.loadTexts:
    ciscoVmpsMIB.setOrganization("Cisco System Inc. ")
if mibBuilder.loadTexts:
    ciscoVmpsMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-vlans@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoVmpsMIB.setDescription("The MIB module for the management of the VLAN Membership Policy Server.")


# Types definitions


# TEXTUAL-CONVENTIONS



class VlanName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )

    if mibBuilder.loadTexts:
        description = "The user friendly ASCII string associated with a VLAN."


# MIB Managed Objects in the order of their OIDs

_CiscoVlanMemberPolicyServerMIBObjects_ObjectIdentity = ObjectIdentity
ciscoVlanMemberPolicyServerMIBObjects = _CiscoVlanMemberPolicyServerMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1)
)
_VmpsInfo_ObjectIdentity = ObjectIdentity
vmpsInfo = _VmpsInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1)
)
_VmpsConfigTable_Object = MibTable
vmpsConfigTable = _VmpsConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 1)
)
if mibBuilder.loadTexts:
    vmpsConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    vmpsConfigTable.setDescription("A table for creating and controling an instance of the VMPS.")
_VmpsConfigEntry_Object = MibTableRow
vmpsConfigEntry = _VmpsConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 1, 1)
)
vmpsConfigEntry.setIndexNames(
    (0, "CISCO-VMPS-MIB", "vmpsIndex"),
)
if mibBuilder.loadTexts:
    vmpsConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    vmpsConfigEntry.setDescription("An entry (conceptual row) in the vmpsConfigTable.")


class _VmpsIndex_Type(Integer32):
    """Custom type vmpsIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_VmpsIndex_Type.__name__ = "Integer32"
_VmpsIndex_Object = MibTableColumn
vmpsIndex = _VmpsIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 1, 1, 1),
    _VmpsIndex_Type()
)
vmpsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vmpsIndex.setStatus("current")
if mibBuilder.loadTexts:
    vmpsIndex.setDescription("An arbitrary index identifying this particular instance of the VMPS. This index need not be consistent across reboots. For devices only supporting one instance of the VMPS this object need only accept the value of 1. Different instances of the VMPS of one device will presumable be for different management domains.")


class _VmpsAdminStatus_Type(Integer32):
    """Custom type vmpsAdminStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("inactive", 2))
    )


_VmpsAdminStatus_Type.__name__ = "Integer32"
_VmpsAdminStatus_Object = MibTableColumn
vmpsAdminStatus = _VmpsAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 1, 1, 2),
    _VmpsAdminStatus_Type()
)
vmpsAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmpsAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    vmpsAdminStatus.setDescription("The desired state of the VMPS as prescribed by the operator. The actions of the agent will, if at all possible, eventually result in the desired state being reflected in the lecsOperStatus.")


class _VmpsDownloadServerAddress_Type(IpAddress):
    """Custom type vmpsDownloadServerAddress based on IpAddress"""
    defaultHexValue = "00000000"


_VmpsDownloadServerAddress_Type.__name__ = "IpAddress"
_VmpsDownloadServerAddress_Object = MibTableColumn
vmpsDownloadServerAddress = _VmpsDownloadServerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 1, 1, 3),
    _VmpsDownloadServerAddress_Type()
)
vmpsDownloadServerAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmpsDownloadServerAddress.setStatus("current")
if mibBuilder.loadTexts:
    vmpsDownloadServerAddress.setDescription("The IP address of the host supplying the TFTP configuration data for the VMPS. If this value of this object is 0.0.0.0 then the VMPS will not attempt to download configuration information.")


class _VmpsConfigFileName_Type(DisplayString):
    """Custom type vmpsConfigFileName based on DisplayString"""
    defaultHexValue = ""


_VmpsConfigFileName_Type.__name__ = "DisplayString"
_VmpsConfigFileName_Object = MibTableColumn
vmpsConfigFileName = _VmpsConfigFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 1, 1, 4),
    _VmpsConfigFileName_Type()
)
vmpsConfigFileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmpsConfigFileName.setStatus("current")
if mibBuilder.loadTexts:
    vmpsConfigFileName.setDescription("The filename of the configuration file the VMPS will attempt to download.")


class _VmpsTriggerDownload_Type(Integer32):
    """Custom type vmpsTriggerDownload based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noOperation", 1),
          ("loadDatabase", 2),
          ("loadRcpDataBase", 3))
    )


_VmpsTriggerDownload_Type.__name__ = "Integer32"
_VmpsTriggerDownload_Object = MibTableColumn
vmpsTriggerDownload = _VmpsTriggerDownload_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 1, 1, 5),
    _VmpsTriggerDownload_Type()
)
vmpsTriggerDownload.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmpsTriggerDownload.setStatus("current")
if mibBuilder.loadTexts:
    vmpsTriggerDownload.setDescription("When set to `loadDatabase' this object will cause the VMPS to initiate a TFTP download of the configuration tables stored at the host identified by the vmpsDownloadServerAddress. Setting to 'loadRcpDataBase' will cause the VMPs to initiate RCP download. A download cannot be preformed unless the host address is properly set. This object will always return noOperation(1) when read. Setting this object to loadDatabase(2) while the vmpsOperStatus is loading(3) is effectively a no-op.")


class _VmpsFallbackVlan_Type(VlanName):
    """Custom type vmpsFallbackVlan based on VlanName"""
    defaultHexValue = ""


_VmpsFallbackVlan_Type.__name__ = "VlanName"
_VmpsFallbackVlan_Object = MibTableColumn
vmpsFallbackVlan = _VmpsFallbackVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 1, 1, 6),
    _VmpsFallbackVlan_Type()
)
vmpsFallbackVlan.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmpsFallbackVlan.setStatus("current")
if mibBuilder.loadTexts:
    vmpsFallbackVlan.setDescription("This is the VLAN returned in the configuration response when a given configuration request contains data that matches nothing in the VMPS database (given the specified classifiers). A value of the empty string signifies that there is no fall-back VLAN.")


class _VmpsSecureMode_Type(Integer32):
    """Custom type vmpsSecureMode based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("secure", 1),
          ("open", 2))
    )


_VmpsSecureMode_Type.__name__ = "Integer32"
_VmpsSecureMode_Object = MibTableColumn
vmpsSecureMode = _VmpsSecureMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 1, 1, 7),
    _VmpsSecureMode_Type()
)
vmpsSecureMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmpsSecureMode.setStatus("current")
if mibBuilder.loadTexts:
    vmpsSecureMode.setDescription("If in secure mode the VMPS will instruct the requesting device to shutdown a port as a result of a match failure.")


class _VmpsManagementDomain_Type(DisplayString):
    """Custom type vmpsManagementDomain based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_VmpsManagementDomain_Type.__name__ = "DisplayString"
_VmpsManagementDomain_Object = MibTableColumn
vmpsManagementDomain = _VmpsManagementDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 1, 1, 8),
    _VmpsManagementDomain_Type()
)
vmpsManagementDomain.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmpsManagementDomain.setStatus("current")
if mibBuilder.loadTexts:
    vmpsManagementDomain.setDescription("The management domain this VMPS is servicing.")
_VmpsRowStatus_Type = RowStatus
_VmpsRowStatus_Object = MibTableColumn
vmpsRowStatus = _VmpsRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 1, 1, 9),
    _VmpsRowStatus_Type()
)
vmpsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmpsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vmpsRowStatus.setDescription("The status of the conceptual row. A valid value of vmpsManagementDomain must be set before the row can become active. Devices that only support one instance of the VMPS may opt to always have a row in this table instantiated and not allow row manipulations.")


class _VmpsRcpRemoteUserName_Type(SnmpAdminString):
    """Custom type vmpsRcpRemoteUserName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_VmpsRcpRemoteUserName_Type.__name__ = "SnmpAdminString"
_VmpsRcpRemoteUserName_Object = MibTableColumn
vmpsRcpRemoteUserName = _VmpsRcpRemoteUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 1, 1, 10),
    _VmpsRcpRemoteUserName_Type()
)
vmpsRcpRemoteUserName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmpsRcpRemoteUserName.setStatus("deprecated")
if mibBuilder.loadTexts:
    vmpsRcpRemoteUserName.setDescription("Remote username for download of the VMPS database file via RCP protocol. This object must be set when vmpsTriggerDownload is set to loadRcpDataBase(3). This object will be have no effect for protocols other than RCP.")
_VmpsRcpRemoteUserName2_Type = SnmpAdminString
_VmpsRcpRemoteUserName2_Object = MibTableColumn
vmpsRcpRemoteUserName2 = _VmpsRcpRemoteUserName2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 1, 1, 11),
    _VmpsRcpRemoteUserName2_Type()
)
vmpsRcpRemoteUserName2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmpsRcpRemoteUserName2.setStatus("current")
if mibBuilder.loadTexts:
    vmpsRcpRemoteUserName2.setDescription("This object deprecates the object vmpsRcpRemoteUserName to support full range, i.e. SIZE(0..255), of TEXTUAL-CONVENTION SnmpAdminString. The object indicates remote username for download of the VMPS database file via RCP protocol. This object must be set when vmpsTriggerDownload is to loadRcpDataBase(3). This object will be have no effect for protocols other than RCP.")
_VmpsStatsTable_Object = MibTable
vmpsStatsTable = _VmpsStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 2)
)
if mibBuilder.loadTexts:
    vmpsStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    vmpsStatsTable.setDescription("Statistics relating to this instance of the VMPS.")
_VmpsStatsEntry_Object = MibTableRow
vmpsStatsEntry = _VmpsStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    vmpsStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    vmpsStatsEntry.setDescription("An entry (conceptual row) in the vmpsStatsTable.")
_VmpsLastRestart_Type = TimeStamp
_VmpsLastRestart_Object = MibTableColumn
vmpsLastRestart = _VmpsLastRestart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 2, 1, 1),
    _VmpsLastRestart_Type()
)
vmpsLastRestart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmpsLastRestart.setStatus("current")
if mibBuilder.loadTexts:
    vmpsLastRestart.setDescription("The value of sysUpTime when the VMPS was last restarted.")
_VmpsInConfigReqs_Type = Counter32
_VmpsInConfigReqs_Object = MibTableColumn
vmpsInConfigReqs = _VmpsInConfigReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 2, 1, 2),
    _VmpsInConfigReqs_Type()
)
vmpsInConfigReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmpsInConfigReqs.setStatus("current")
if mibBuilder.loadTexts:
    vmpsInConfigReqs.setDescription("The total number of configure requests, including vmpsInConfigErrors, that have been received by the VMPS.")
_VmpsInConfigErrors_Type = Counter32
_VmpsInConfigErrors_Object = MibTableColumn
vmpsInConfigErrors = _VmpsInConfigErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 2, 1, 3),
    _VmpsInConfigErrors_Type()
)
vmpsInConfigErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmpsInConfigErrors.setStatus("current")
if mibBuilder.loadTexts:
    vmpsInConfigErrors.setDescription("Then number of packets received by the VMPS but which were not correctly formatted configure requests.")
_VmpsOutConfigFails_Type = Counter32
_VmpsOutConfigFails_Object = MibTableColumn
vmpsOutConfigFails = _VmpsOutConfigFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 2, 1, 4),
    _VmpsOutConfigFails_Type()
)
vmpsOutConfigFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmpsOutConfigFails.setStatus("current")
if mibBuilder.loadTexts:
    vmpsOutConfigFails.setDescription("The number of configure responses sent by this particular VMPS whose status was other than success.")
_VmpsLastFailClient_Type = MacAddress
_VmpsLastFailClient_Object = MibTableColumn
vmpsLastFailClient = _VmpsLastFailClient_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 2, 1, 5),
    _VmpsLastFailClient_Type()
)
vmpsLastFailClient.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmpsLastFailClient.setStatus("current")
if mibBuilder.loadTexts:
    vmpsLastFailClient.setDescription("The MAC address of the VLAN client whose last configuration request was rejected. This MAC address will be for the VLAN client who was delivered the last configure response that caused the vmpsOutConfigFails object to increment. This value is taken directly from the configure request and is not guaranteed to be correctly identify a client.")


class _VmpsOperStatus_Type(Integer32):
    """Custom type vmpsOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("inactive", 2),
          ("loading", 3))
    )


_VmpsOperStatus_Type.__name__ = "Integer32"
_VmpsOperStatus_Object = MibTableColumn
vmpsOperStatus = _VmpsOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 1, 2, 1, 6),
    _VmpsOperStatus_Type()
)
vmpsOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmpsOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    vmpsOperStatus.setDescription("This object reflects the actual state of the VMPS which may differ from that of the vmpsAdminStatus object. This can occur when the configuration database fails to load but the corresponding vmpsAdminStatus is `active'. The state loading(3) indicates that the VMPS is currently loading the configuration database from the TFTP server.")
_VmpsDatabase_ObjectIdentity = ObjectIdentity
vmpsDatabase = _VmpsDatabase_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2)
)
_VmpsMacConfigTable_Object = MibTable
vmpsMacConfigTable = _VmpsMacConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 1)
)
if mibBuilder.loadTexts:
    vmpsMacConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    vmpsMacConfigTable.setDescription("A (conceptual) table utilized by a VMPS to map a MAC address of a end station to a VLAN.")
_VmpsMacConfigEntry_Object = MibTableRow
vmpsMacConfigEntry = _VmpsMacConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 1, 1)
)
vmpsMacConfigEntry.setIndexNames(
    (0, "CISCO-VMPS-MIB", "vmpsIndex"),
    (0, "CISCO-VMPS-MIB", "vmpsMacConfigAddress"),
)
if mibBuilder.loadTexts:
    vmpsMacConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    vmpsMacConfigEntry.setDescription("An entry (conceptual row) of a mapping between a MAC address in utilization by an end station and a VLAN.")
_VmpsMacConfigAddress_Type = MacAddress
_VmpsMacConfigAddress_Object = MibTableColumn
vmpsMacConfigAddress = _VmpsMacConfigAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 1, 1, 1),
    _VmpsMacConfigAddress_Type()
)
vmpsMacConfigAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vmpsMacConfigAddress.setStatus("current")
if mibBuilder.loadTexts:
    vmpsMacConfigAddress.setDescription("The MAC address of an end station to be associated with an VLAN.")
_VmpsMacConfigVlan_Type = VlanName
_VmpsMacConfigVlan_Object = MibTableColumn
vmpsMacConfigVlan = _VmpsMacConfigVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 1, 1, 2),
    _VmpsMacConfigVlan_Type()
)
vmpsMacConfigVlan.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmpsMacConfigVlan.setStatus("current")
if mibBuilder.loadTexts:
    vmpsMacConfigVlan.setDescription("A VLAN that will be returned to an end station that provides the corresponding MAC address in a configuration request. A zero length string indicates that the corresponding MAC address is not permitted on any VLANs, including the fall-back.")
_VmpsMacConfigLastAccessed_Type = TimeStamp
_VmpsMacConfigLastAccessed_Object = MibTableColumn
vmpsMacConfigLastAccessed = _VmpsMacConfigLastAccessed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 1, 1, 3),
    _VmpsMacConfigLastAccessed_Type()
)
vmpsMacConfigLastAccessed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmpsMacConfigLastAccessed.setStatus("current")
if mibBuilder.loadTexts:
    vmpsMacConfigLastAccessed.setDescription("The value of sysUpTime when this entry was last used to map a MAC address to a VLAN name. Managers may opt to use this object to garbage collect entries that have not been used for a prolonged period of time.")
_VmpsMacConfigLastRequestor_Type = IpAddress
_VmpsMacConfigLastRequestor_Object = MibTableColumn
vmpsMacConfigLastRequestor = _VmpsMacConfigLastRequestor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 1, 1, 4),
    _VmpsMacConfigLastRequestor_Type()
)
vmpsMacConfigLastRequestor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmpsMacConfigLastRequestor.setStatus("current")
if mibBuilder.loadTexts:
    vmpsMacConfigLastRequestor.setDescription("The IP address of the device that requested the VLAN associated with the MAC of this row. The manager may use this object in an attempt to locate where a dynamic host currently resides.")
_VmpsMacConfigLastRequestPortId_Type = DisplayString
_VmpsMacConfigLastRequestPortId_Object = MibTableColumn
vmpsMacConfigLastRequestPortId = _VmpsMacConfigLastRequestPortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 1, 1, 5),
    _VmpsMacConfigLastRequestPortId_Type()
)
vmpsMacConfigLastRequestPortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmpsMacConfigLastRequestPortId.setStatus("current")
if mibBuilder.loadTexts:
    vmpsMacConfigLastRequestPortId.setDescription("The ID of the port included in the configuration request that corresponded to the designated entry in this table.")


class _VmpsMacConfigLastResponseStatus_Type(Integer32):
    """Custom type vmpsMacConfigLastResponseStatus based on Integer32"""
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
        *(("success", 1),
          ("versionNotSupported", 2),
          ("insufficientResources", 3),
          ("accessDenied", 4),
          ("portShutdown", 5),
          ("unknownManagementDomain", 6))
    )


_VmpsMacConfigLastResponseStatus_Type.__name__ = "Integer32"
_VmpsMacConfigLastResponseStatus_Object = MibTableColumn
vmpsMacConfigLastResponseStatus = _VmpsMacConfigLastResponseStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 1, 1, 6),
    _VmpsMacConfigLastResponseStatus_Type()
)
vmpsMacConfigLastResponseStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmpsMacConfigLastResponseStatus.setStatus("current")
if mibBuilder.loadTexts:
    vmpsMacConfigLastResponseStatus.setDescription("The value of the status field in the response for the last configure request for this MAC-address.")
_VmpsMacConfigStatus_Type = RowStatus
_VmpsMacConfigStatus_Object = MibTableColumn
vmpsMacConfigStatus = _VmpsMacConfigStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 1, 1, 7),
    _VmpsMacConfigStatus_Type()
)
vmpsMacConfigStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmpsMacConfigStatus.setStatus("current")
if mibBuilder.loadTexts:
    vmpsMacConfigStatus.setDescription("The row cannot be set to `active' until an appropriate value exists for vmpsMacConfigVlan.")
_VmpsVlanConfigTable_Object = MibTable
vmpsVlanConfigTable = _VmpsVlanConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 2)
)
if mibBuilder.loadTexts:
    vmpsVlanConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    vmpsVlanConfigTable.setDescription("A list of VLANs with restricted access from dynamic ports. This list takes the form of a group of VLANs and a group of ports permitted for those VLANs. If no entry exists for a particular VLAN then there are no restrictions as to what ports are allowed to access that VLAN. If entries exist for a VLAN, then all ports not explicitly permitted for that VLAN are denied access (in the form of a failed configuration response).")
_VmpsVlanConfigEntry_Object = MibTableRow
vmpsVlanConfigEntry = _VmpsVlanConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 2, 1)
)
vmpsVlanConfigEntry.setIndexNames(
    (0, "CISCO-VMPS-MIB", "vmpsIndex"),
    (0, "CISCO-VMPS-MIB", "vmpsVlanName"),
    (0, "CISCO-VMPS-MIB", "vmpsDeviceId"),
    (0, "CISCO-VMPS-MIB", "vmpsPortName"),
)
if mibBuilder.loadTexts:
    vmpsVlanConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    vmpsVlanConfigEntry.setDescription("An entry (conceptual row) in the vmpsVlanConfigTable.")
_VmpsVlanName_Type = VlanName
_VmpsVlanName_Object = MibTableColumn
vmpsVlanName = _VmpsVlanName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 2, 1, 1),
    _VmpsVlanName_Type()
)
vmpsVlanName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vmpsVlanName.setStatus("current")
if mibBuilder.loadTexts:
    vmpsVlanName.setDescription("The VLAN name associated with a group of ports which are allowed access to that VLAN dynamically.")
_VmpsDeviceId_Type = IpAddress
_VmpsDeviceId_Object = MibTableColumn
vmpsDeviceId = _VmpsDeviceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 2, 1, 2),
    _VmpsDeviceId_Type()
)
vmpsDeviceId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vmpsDeviceId.setStatus("current")
if mibBuilder.loadTexts:
    vmpsDeviceId.setDescription("The IP address of the device containing the permitted ports.")
_VmpsPortName_Type = DisplayString
_VmpsPortName_Object = MibTableColumn
vmpsPortName = _VmpsPortName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 2, 1, 3),
    _VmpsPortName_Type()
)
vmpsPortName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vmpsPortName.setStatus("current")
if mibBuilder.loadTexts:
    vmpsPortName.setDescription("The ifName of the port on which dynamic access to the specified VLAN is allowed.")
_VmpsVlanConfigStatus_Type = RowStatus
_VmpsVlanConfigStatus_Object = MibTableColumn
vmpsVlanConfigStatus = _VmpsVlanConfigStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 2, 2, 1, 4),
    _VmpsVlanConfigStatus_Type()
)
vmpsVlanConfigStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmpsVlanConfigStatus.setStatus("current")
if mibBuilder.loadTexts:
    vmpsVlanConfigStatus.setDescription("The status object associated with the conceptual row.")
_VmpsGlobalConfig_ObjectIdentity = ObjectIdentity
vmpsGlobalConfig = _VmpsGlobalConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 3)
)
_VmpsAutoBackupEnable_Type = TruthValue
_VmpsAutoBackupEnable_Object = MibScalar
vmpsAutoBackupEnable = _VmpsAutoBackupEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 3, 1),
    _VmpsAutoBackupEnable_Type()
)
vmpsAutoBackupEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmpsAutoBackupEnable.setStatus("current")
if mibBuilder.loadTexts:
    vmpsAutoBackupEnable.setDescription("This object enables or disables the auto-save of the downloaded VMPS configuration on to a local storage of the device. If the value is set to 'true', the VMPS configuration will be backed up into the location specified by vmpsAutoBackupFileName everytime the configuration file is downloaded.")
_VmpsAutoBackupFileName_Type = SnmpAdminString
_VmpsAutoBackupFileName_Object = MibScalar
vmpsAutoBackupFileName = _VmpsAutoBackupFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 1, 3, 2),
    _VmpsAutoBackupFileName_Type()
)
vmpsAutoBackupFileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmpsAutoBackupFileName.setStatus("current")
if mibBuilder.loadTexts:
    vmpsAutoBackupFileName.setDescription("This object specifies the VMPS back-up configuration location, in the format of <devices>:[<filename>]. <device> can be (but not limited to): flash, bootflash, slot0, slot1, disk0.")
_CiscoVlanMemberPolicyServerMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoVlanMemberPolicyServerMIBNotifications = _CiscoVlanMemberPolicyServerMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 2)
)
_CiscoVlanMemberPolicyServerMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVlanMemberPolicyServerMIBConformance = _CiscoVlanMemberPolicyServerMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 3)
)
_CiscoVlanMemberPolicyServerMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVlanMemberPolicyServerMIBCompliances = _CiscoVlanMemberPolicyServerMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 3, 1)
)
_CiscoVlanMemberPolicyServerMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVlanMemberPolicyServerMIBGroups = _CiscoVlanMemberPolicyServerMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 3, 2)
)
vmpsConfigEntry.registerAugmentions(
    ("CISCO-VMPS-MIB",
     "vmpsStatsEntry")
)
vmpsStatsEntry.setIndexNames(*vmpsConfigEntry.getIndexNames())

# Managed Objects groups

ciscoVlanMemberPolicyServerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 3, 2, 1)
)
ciscoVlanMemberPolicyServerGroup.setObjects(
      *(("CISCO-VMPS-MIB", "vmpsLastRestart"),
        ("CISCO-VMPS-MIB", "vmpsInConfigReqs"),
        ("CISCO-VMPS-MIB", "vmpsInConfigErrors"),
        ("CISCO-VMPS-MIB", "vmpsOutConfigFails"),
        ("CISCO-VMPS-MIB", "vmpsLastFailClient"),
        ("CISCO-VMPS-MIB", "vmpsOperStatus"),
        ("CISCO-VMPS-MIB", "vmpsAdminStatus"),
        ("CISCO-VMPS-MIB", "vmpsDownloadServerAddress"),
        ("CISCO-VMPS-MIB", "vmpsConfigFileName"),
        ("CISCO-VMPS-MIB", "vmpsTriggerDownload"),
        ("CISCO-VMPS-MIB", "vmpsFallbackVlan"),
        ("CISCO-VMPS-MIB", "vmpsSecureMode"),
        ("CISCO-VMPS-MIB", "vmpsManagementDomain"),
        ("CISCO-VMPS-MIB", "vmpsRowStatus"),
        ("CISCO-VMPS-MIB", "vmpsMacConfigVlan"),
        ("CISCO-VMPS-MIB", "vmpsMacConfigLastAccessed"),
        ("CISCO-VMPS-MIB", "vmpsMacConfigLastRequestor"),
        ("CISCO-VMPS-MIB", "vmpsMacConfigLastRequestPortId"),
        ("CISCO-VMPS-MIB", "vmpsMacConfigLastResponseStatus"),
        ("CISCO-VMPS-MIB", "vmpsMacConfigStatus"),
        ("CISCO-VMPS-MIB", "vmpsVlanConfigStatus"))
)
if mibBuilder.loadTexts:
    ciscoVlanMemberPolicyServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVlanMemberPolicyServerGroup.setDescription("A collection of objects for the managing of VMPS operation.")

ciscoVlanMemberPolicyServerRcpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 3, 2, 2)
)
ciscoVlanMemberPolicyServerRcpGroup.setObjects(
    ("CISCO-VMPS-MIB", "vmpsRcpRemoteUserName")
)
if mibBuilder.loadTexts:
    ciscoVlanMemberPolicyServerRcpGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoVlanMemberPolicyServerRcpGroup.setDescription("Group to support RCP downnload of VMPS database.")

ciscoVmpsAutoBackupGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 3, 2, 3)
)
ciscoVmpsAutoBackupGroup.setObjects(
      *(("CISCO-VMPS-MIB", "vmpsAutoBackupEnable"),
        ("CISCO-VMPS-MIB", "vmpsAutoBackupFileName"))
)
if mibBuilder.loadTexts:
    ciscoVmpsAutoBackupGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVmpsAutoBackupGroup.setDescription("Group to support auto backup of downloaded VMPS configuration.")

ciscoVlanMemberPolicyServerRcpGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 3, 2, 4)
)
ciscoVlanMemberPolicyServerRcpGroup2.setObjects(
    ("CISCO-VMPS-MIB", "vmpsRcpRemoteUserName2")
)
if mibBuilder.loadTexts:
    ciscoVlanMemberPolicyServerRcpGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVlanMemberPolicyServerRcpGroup2.setDescription("Group to support RCP downnload of VMPS database.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVlanMemberPolicyServerMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 3, 1, 1)
)
ciscoVlanMemberPolicyServerMIBCompliance.setObjects(
    ("CISCO-VMPS-MIB", "ciscoVlanMemberPolicyServerGroup")
)
if mibBuilder.loadTexts:
    ciscoVlanMemberPolicyServerMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoVlanMemberPolicyServerMIBCompliance.setDescription("The compliance statement for entities which implement the VMPS MIB. This statement is replaced by ciscoVmpsMIBCompliance2.")

ciscoVmpsMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 3, 1, 2)
)
ciscoVmpsMIBCompliance2.setObjects(
      *(("CISCO-VMPS-MIB", "ciscoVlanMemberPolicyServerGroup"),
        ("CISCO-VMPS-MIB", "ciscoVlanMemberPolicyServerRcpGroup"),
        ("CISCO-VMPS-MIB", "ciscoVmpsAutoBackupGroup"))
)
if mibBuilder.loadTexts:
    ciscoVmpsMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoVmpsMIBCompliance2.setDescription("The compliance statement for entities which implement the VMPS MIB. This statement is replaced by ciscoVmpsMIBCompliance3.")

ciscoVmpsMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 53, 3, 1, 3)
)
ciscoVmpsMIBCompliance3.setObjects(
      *(("CISCO-VMPS-MIB", "ciscoVlanMemberPolicyServerGroup"),
        ("CISCO-VMPS-MIB", "ciscoVmpsAutoBackupGroup"),
        ("CISCO-VMPS-MIB", "ciscoVlanMemberPolicyServerRcpGroup2"))
)
if mibBuilder.loadTexts:
    ciscoVmpsMIBCompliance3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVmpsMIBCompliance3.setDescription("The compliance statement for entities which implement the VMPS MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VMPS-MIB",
    **{"VlanName": VlanName,
       "ciscoVmpsMIB": ciscoVmpsMIB,
       "ciscoVlanMemberPolicyServerMIBObjects": ciscoVlanMemberPolicyServerMIBObjects,
       "vmpsInfo": vmpsInfo,
       "vmpsConfigTable": vmpsConfigTable,
       "vmpsConfigEntry": vmpsConfigEntry,
       "vmpsIndex": vmpsIndex,
       "vmpsAdminStatus": vmpsAdminStatus,
       "vmpsDownloadServerAddress": vmpsDownloadServerAddress,
       "vmpsConfigFileName": vmpsConfigFileName,
       "vmpsTriggerDownload": vmpsTriggerDownload,
       "vmpsFallbackVlan": vmpsFallbackVlan,
       "vmpsSecureMode": vmpsSecureMode,
       "vmpsManagementDomain": vmpsManagementDomain,
       "vmpsRowStatus": vmpsRowStatus,
       "vmpsRcpRemoteUserName": vmpsRcpRemoteUserName,
       "vmpsRcpRemoteUserName2": vmpsRcpRemoteUserName2,
       "vmpsStatsTable": vmpsStatsTable,
       "vmpsStatsEntry": vmpsStatsEntry,
       "vmpsLastRestart": vmpsLastRestart,
       "vmpsInConfigReqs": vmpsInConfigReqs,
       "vmpsInConfigErrors": vmpsInConfigErrors,
       "vmpsOutConfigFails": vmpsOutConfigFails,
       "vmpsLastFailClient": vmpsLastFailClient,
       "vmpsOperStatus": vmpsOperStatus,
       "vmpsDatabase": vmpsDatabase,
       "vmpsMacConfigTable": vmpsMacConfigTable,
       "vmpsMacConfigEntry": vmpsMacConfigEntry,
       "vmpsMacConfigAddress": vmpsMacConfigAddress,
       "vmpsMacConfigVlan": vmpsMacConfigVlan,
       "vmpsMacConfigLastAccessed": vmpsMacConfigLastAccessed,
       "vmpsMacConfigLastRequestor": vmpsMacConfigLastRequestor,
       "vmpsMacConfigLastRequestPortId": vmpsMacConfigLastRequestPortId,
       "vmpsMacConfigLastResponseStatus": vmpsMacConfigLastResponseStatus,
       "vmpsMacConfigStatus": vmpsMacConfigStatus,
       "vmpsVlanConfigTable": vmpsVlanConfigTable,
       "vmpsVlanConfigEntry": vmpsVlanConfigEntry,
       "vmpsVlanName": vmpsVlanName,
       "vmpsDeviceId": vmpsDeviceId,
       "vmpsPortName": vmpsPortName,
       "vmpsVlanConfigStatus": vmpsVlanConfigStatus,
       "vmpsGlobalConfig": vmpsGlobalConfig,
       "vmpsAutoBackupEnable": vmpsAutoBackupEnable,
       "vmpsAutoBackupFileName": vmpsAutoBackupFileName,
       "ciscoVlanMemberPolicyServerMIBNotifications": ciscoVlanMemberPolicyServerMIBNotifications,
       "ciscoVlanMemberPolicyServerMIBConformance": ciscoVlanMemberPolicyServerMIBConformance,
       "ciscoVlanMemberPolicyServerMIBCompliances": ciscoVlanMemberPolicyServerMIBCompliances,
       "ciscoVlanMemberPolicyServerMIBCompliance": ciscoVlanMemberPolicyServerMIBCompliance,
       "ciscoVmpsMIBCompliance2": ciscoVmpsMIBCompliance2,
       "ciscoVmpsMIBCompliance3": ciscoVmpsMIBCompliance3,
       "ciscoVlanMemberPolicyServerMIBGroups": ciscoVlanMemberPolicyServerMIBGroups,
       "ciscoVlanMemberPolicyServerGroup": ciscoVlanMemberPolicyServerGroup,
       "ciscoVlanMemberPolicyServerRcpGroup": ciscoVlanMemberPolicyServerRcpGroup,
       "ciscoVmpsAutoBackupGroup": ciscoVmpsAutoBackupGroup,
       "ciscoVlanMemberPolicyServerRcpGroup2": ciscoVlanMemberPolicyServerRcpGroup2}
)
