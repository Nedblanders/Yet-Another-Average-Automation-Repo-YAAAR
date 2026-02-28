# SNMP MIB module (CISCO-DIGITAL-MEDIA-SYSTEMS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DIGITAL-MEDIA-SYSTEMS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:57 2026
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

(DateAndTime,
 DisplayString,
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoDigitalMediaSystemsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655)
)
if mibBuilder.loadTexts:
    ciscoDigitalMediaSystemsMIB.setRevisions(
        ("2011-09-07 00:00",
         "2011-07-29 00:00",
         "2009-10-12 00:00",
         "2008-05-15 00:00")
    )
if mibBuilder.loadTexts:
    ciscoDigitalMediaSystemsMIB.setLastUpdated("201109070000Z")
if mibBuilder.loadTexts:
    ciscoDigitalMediaSystemsMIB.setOrganization("Cisco Systems")
if mibBuilder.loadTexts:
    ciscoDigitalMediaSystemsMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134-1700 USA Tel: +1 800 553-NETS E-mail: cs-dms@cisco.com")
if mibBuilder.loadTexts:
    ciscoDigitalMediaSystemsMIB.setDescription("Acronyms and Definitions The following acronyms and terms are used in this document: DMS: Digital Media Systems DAM: Digital Asset Management System DMM: Digital Media Manager Application VP : Video Portal Application DSM: Digital Signage Manager Application ETV: Enterprise TV Manager Application DMP: Cisco Digital Media Player LAN: Local Area Network Group: A collection of DMS users grouped and managed together as a single entity for administrative convenience. Overview of the MIB This is a MIB Module for managing and monitoring the physical and logical structures in Cisco Digital Media Management System. The MIB reflects the structure as follows: * show DMS as an coherent, abstract media management system * indicate the physical inventory of DMS * indicate the media management features active (licensed) in the system. * show the streaming and storage components and their activity * elements of DMS security * external servers used by the system * events and alarms Hence, the MIB contains eight major groups of objects organized as follows: a) DMS System Group: This section models distributed DMS as a single abstract system. b) DMS Features Group: This section lists the DMS functions that this installation is licensed to perform and those that it is not. c) DMS Inventory Group: This section lists the physical elements that this installation of DMS comprises. d) Servers Group: This section models the external servers used by this installation of DMS. e) Digital Asset Management (DAM) Services Group: This section models the state and activity of various content management services that this installation of DMS is equipped with. The loose term 'content management' has been intentionally used to as to be able to accommodate more content management services in this model as they evolve. f) Security Group: This section defines the security configuration and activity of this installation of DMS. g) Fault Tolerance Group: This section models the redundancy (failover and load balancing) configuration of this installation of DMS and the associated activity. h) User Management Group: This section models the configured DMS users, groups and the associated activity. i) Events and Faults Group: This section models the events, alarms and notifications reported by this installation of DMS. j) Capacity Group: This section is planned for the future and would define the limits and capacities of functions of DMS. These include limits such as the type of media encodings that are supported, the maximum number of media players that may be managed etc. k) Resource Usage Group: This section is planned for the future and would define the current resource usage by DMS. This would include the amount of storage used by DMS, the number of encoders currently in use etc. l) Threshold group (allows definition of high water marks) This section is planned for the future and would allow the management entity to define thresholds to set high water marks on critical metrics. m) Notifications This section defines notifications to signal significant events pertaining to this installation of DMS.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CDmsUserAuthenMethod(TextualConvention, Integer32):
    status = "current"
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
              9)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("other", 2),
          ("radius", 3),
          ("tacacsPlus", 4),
          ("kerberos", 5),
          ("local", 6),
          ("ldap", 7),
          ("ntlm", 8),
          ("sdi", 9))
    )

    if mibBuilder.loadTexts:
        description = "The mechanism used to authenticate the user. radius: User authentication is performed using RADIUS protocol. tacacsPlus: Authentication is performed using TACACS+ protocol. kerberos: Authentication is performed using Kerberos protocol. local: Authentication is performed using local username/password database. ldap: Authentication is performed using the Lightweight Directory Access Protocol. ntlm: Authentication is performed using the NT LAN Manager Protocol. sdi: Authentication is performed using the RSA SecurId Authentication Protocol. The value 'other' has been listed to allow for the MIB to support proprietary authentication methods not listed here. When the authentication method is 'none', authentication is disabled for all appliances of DMS except for the administrative module (DMM), which is still secured using local authentication."


class CDmsServerType(TextualConvention, Integer32):
    status = "current"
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
        *(("other", 1),
          ("dnsServer", 2),
          ("ldapServer", 3),
          ("snmpServer", 4),
          ("smtpServer", 5),
          ("syslogServer", 6),
          ("aaaServer", 7),
          ("ntpServer", 8))
    )

    if mibBuilder.loadTexts:
        description = "The type of the external server used by DMS."


class CDmsElementType(TextualConvention, Integer32):
    status = "current"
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
        *(("other", 1),
          ("encoder", 2),
          ("videoPortal", 3),
          ("mediaPlayer", 4),
          ("transCoder", 5),
          ("storageServer", 6),
          ("streamingServer", 7),
          ("dmm", 8))
    )

    if mibBuilder.loadTexts:
        description = "The type of the DMS inventory element. DMS supports the following inventory element types among other types: 'other': other type not represented by any other enum value 'encoder': device capable of encoding video media to be streamed to DMS endpoints 'videoPortal': endpoint that delivers video to desktops 'mediaPlayer': endpoint that delivers video to large LCDs 'transCoder': device capable of transcoding video from one format to another 'storageServer': device capable of storing media 'streamingServer': device capable of serving media as a stream 'dmm': DMS administrative node"


class CDmsFunctionalStatus(TextualConvention, Integer32):
    status = "current"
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
        *(("other", 1),
          ("initialize", 2),
          ("active", 3),
          ("shutdown", 4),
          ("standby", 5))
    )

    if mibBuilder.loadTexts:
        description = "The status of a DMS functional component. other: the component is in an unknown status. initialize: the component is in the process of starting up. active: the component is active and servicing requests. shutdown: the component is shut down or is shutting down. standby: the component is not servicing requests but is ready to do when needed. Objects of this type may be used to reboot a DMS element by setting value of the object to initialize(1). Management entity may not write values initialize(1) or active(2) onto objects of this type. Doing so would cause the managed entity to return an error condition."


class CDmsEmailAddress(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )

    if mibBuilder.loadTexts:
        description = "The type used to denote the email address."


class CDmsLicensedFeature(TextualConvention, Integer32):
    status = "current"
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
              10,
              11)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("base", 2),
          ("deskTopVideo", 3),
          ("liveWebcastEnabler", 4),
          ("digitalSignage", 5),
          ("enterpriseTv", 6),
          ("snmpManagement", 7),
          ("digitalMediaPlayer", 8),
          ("digitalMediaPlayerAuthorPack", 9),
          ("digitalMedialPlayerProofOfPlayPack", 10),
          ("clustering", 11))
    )

    if mibBuilder.loadTexts:
        description = "The identity of a licensed features of DMS. other : a product function not covered by any of the other enumerations listed below. base : Digital Media Manager Base License. deskTopVideo : Show and Share Module. liveWebcastEnabler : Show and share Live Event Module. digitalSignage : Digital Signs Module. enterpriseTv : Cast Module. snmpManagement : SNMP Notifications Module. digitalMediaPlayer : Digital Media Player Pack. digitalMediaPlayerAuthorPack : Show and Share Content Authour Pack. digitalMedialPlayerProofOfPlayPack : Proof of Play Module. clustering : the function to configure DMS high availability."


# MIB Managed Objects in the order of their OIDs

_CiscoDmsMonitorMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoDmsMonitorMIBNotifs = _CiscoDmsMonitorMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 0)
)
_CiscoDmsMonitorMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDmsMonitorMIBObjects = _CiscoDmsMonitorMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1)
)
_CdmsSystem_ObjectIdentity = ObjectIdentity
cdmsSystem = _CdmsSystem_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 1)
)


class _CdmsMajorVersion_Type(SnmpAdminString):
    """Custom type cdmsMajorVersion based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_CdmsMajorVersion_Type.__name__ = "SnmpAdminString"
_CdmsMajorVersion_Object = MibScalar
cdmsMajorVersion = _CdmsMajorVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 1, 1),
    _CdmsMajorVersion_Type()
)
cdmsMajorVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsMajorVersion.setStatus("current")
if mibBuilder.loadTexts:
    cdmsMajorVersion.setDescription("A string which indicates the major version of this managed instance of Digital Media System.")


class _CdmsMinorVersion_Type(SnmpAdminString):
    """Custom type cdmsMinorVersion based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_CdmsMinorVersion_Type.__name__ = "SnmpAdminString"
_CdmsMinorVersion_Object = MibScalar
cdmsMinorVersion = _CdmsMinorVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 1, 2),
    _CdmsMinorVersion_Type()
)
cdmsMinorVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsMinorVersion.setStatus("current")
if mibBuilder.loadTexts:
    cdmsMinorVersion.setDescription("A string which indicates the minor version of this managed instance of Digital Media System.")


class _CdmsPatchVersion_Type(SnmpAdminString):
    """Custom type cdmsPatchVersion based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_CdmsPatchVersion_Type.__name__ = "SnmpAdminString"
_CdmsPatchVersion_Object = MibScalar
cdmsPatchVersion = _CdmsPatchVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 1, 3),
    _CdmsPatchVersion_Type()
)
cdmsPatchVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsPatchVersion.setStatus("current")
if mibBuilder.loadTexts:
    cdmsPatchVersion.setDescription("A string which indicates the patch version of this managed instance of Digital Media System.")
_CdmsAdministrator_Type = CDmsEmailAddress
_CdmsAdministrator_Object = MibScalar
cdmsAdministrator = _CdmsAdministrator_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 1, 4),
    _CdmsAdministrator_Type()
)
cdmsAdministrator.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdmsAdministrator.setStatus("current")
if mibBuilder.loadTexts:
    cdmsAdministrator.setDescription("The email address of the administrator of this DMS system.")
_CdmsFeatures_ObjectIdentity = ObjectIdentity
cdmsFeatures = _CdmsFeatures_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 2)
)
_CdmsFeatureSummary_ObjectIdentity = ObjectIdentity
cdmsFeatureSummary = _CdmsFeatureSummary_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 2, 1)
)
_CdmsLicensableFeatures_Type = Unsigned32
_CdmsLicensableFeatures_Object = MibScalar
cdmsLicensableFeatures = _CdmsLicensableFeatures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 2, 1, 1),
    _CdmsLicensableFeatures_Type()
)
cdmsLicensableFeatures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsLicensableFeatures.setStatus("current")
if mibBuilder.loadTexts:
    cdmsLicensableFeatures.setDescription("The total number of licensable features available in this version of DMS.")
_CdmsLicensedFeatures_Type = Unsigned32
_CdmsLicensedFeatures_Object = MibScalar
cdmsLicensedFeatures = _CdmsLicensedFeatures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 2, 1, 2),
    _CdmsLicensedFeatures_Type()
)
cdmsLicensedFeatures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsLicensedFeatures.setStatus("current")
if mibBuilder.loadTexts:
    cdmsLicensedFeatures.setDescription("The number of licensable features licensed in this installation of DMS.")
_CdmsLastLicenseUpdate_Type = DateAndTime
_CdmsLastLicenseUpdate_Object = MibScalar
cdmsLastLicenseUpdate = _CdmsLastLicenseUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 2, 1, 3),
    _CdmsLastLicenseUpdate_Type()
)
cdmsLastLicenseUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsLastLicenseUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cdmsLastLicenseUpdate.setDescription("The date on which the last license upgrade was performed.")
_CdmsLicensedFeatureTable_Object = MibTable
cdmsLicensedFeatureTable = _CdmsLicensedFeatureTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cdmsLicensedFeatureTable.setStatus("current")
if mibBuilder.loadTexts:
    cdmsLicensedFeatureTable.setDescription("This table lists all the DMS features licensed by this installation of DMS.")
_CdmsLicensedFeatureEntry_Object = MibTableRow
cdmsLicensedFeatureEntry = _CdmsLicensedFeatureEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 2, 2, 1)
)
cdmsLicensedFeatureEntry.setIndexNames(
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsLicensedFeature"),
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsLicensedFeatureIndex"),
)
if mibBuilder.loadTexts:
    cdmsLicensedFeatureEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdmsLicensedFeatureEntry.setDescription("Each entry contains the attributes of one DMS licensed feature. An entry in this table is created for each licensed feature detected by the system.")
_CdmsLicensedFeature_Type = CDmsLicensedFeature
_CdmsLicensedFeature_Object = MibTableColumn
cdmsLicensedFeature = _CdmsLicensedFeature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 2, 2, 1, 1),
    _CdmsLicensedFeature_Type()
)
cdmsLicensedFeature.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsLicensedFeature.setStatus("current")
if mibBuilder.loadTexts:
    cdmsLicensedFeature.setDescription("The identity of a DMS feature which is licensed by this installation.")


class _CdmsLicensedFeatureIndex_Type(Unsigned32):
    """Custom type cdmsLicensedFeatureIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4096),
    )


_CdmsLicensedFeatureIndex_Type.__name__ = "Unsigned32"
_CdmsLicensedFeatureIndex_Object = MibTableColumn
cdmsLicensedFeatureIndex = _CdmsLicensedFeatureIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 2, 2, 1, 2),
    _CdmsLicensedFeatureIndex_Type()
)
cdmsLicensedFeatureIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsLicensedFeatureIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdmsLicensedFeatureIndex.setDescription("The unique identifier of the DMS feature licensed by this installation. The same feature may be licensed multiple times with different limits. Hence this discriminator is required.")


class _CdmsLicensedFeatureLimit_Type(Unsigned32):
    """Custom type cdmsLicensedFeatureLimit based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CdmsLicensedFeatureLimit_Type.__name__ = "Unsigned32"
_CdmsLicensedFeatureLimit_Object = MibTableColumn
cdmsLicensedFeatureLimit = _CdmsLicensedFeatureLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 2, 2, 1, 3),
    _CdmsLicensedFeatureLimit_Type()
)
cdmsLicensedFeatureLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsLicensedFeatureLimit.setStatus("deprecated")
if mibBuilder.loadTexts:
    cdmsLicensedFeatureLimit.setDescription("The limit on this licensed features in terms of number of elements that may be operational with this DMS feature. Limits do not apply to all DMS features; where the limit is inapplicable, the value of this object will be set to 0. cdmsLicensedFeatureLimit object is superseded by cdmsLicensedFeatureLimitRev1.")
_CdmsLicensedFeatureDescription_Type = SnmpAdminString
_CdmsLicensedFeatureDescription_Object = MibTableColumn
cdmsLicensedFeatureDescription = _CdmsLicensedFeatureDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 2, 2, 1, 4),
    _CdmsLicensedFeatureDescription_Type()
)
cdmsLicensedFeatureDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsLicensedFeatureDescription.setStatus("current")
if mibBuilder.loadTexts:
    cdmsLicensedFeatureDescription.setDescription("A human readable description of this DMS feature and its limits.")
_CdmsLicensedFeatureInstallDate_Type = DateAndTime
_CdmsLicensedFeatureInstallDate_Object = MibTableColumn
cdmsLicensedFeatureInstallDate = _CdmsLicensedFeatureInstallDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 2, 2, 1, 5),
    _CdmsLicensedFeatureInstallDate_Type()
)
cdmsLicensedFeatureInstallDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsLicensedFeatureInstallDate.setStatus("current")
if mibBuilder.loadTexts:
    cdmsLicensedFeatureInstallDate.setDescription("The date on which the DMS licensed feature corresponding this conceptual row was first enabled.")


class _CdmsLicensedFeatureLimitRev1_Type(Integer32):
    """Custom type cdmsLicensedFeatureLimitRev1 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-3, 2147483647),
    )


_CdmsLicensedFeatureLimitRev1_Type.__name__ = "Integer32"
_CdmsLicensedFeatureLimitRev1_Object = MibTableColumn
cdmsLicensedFeatureLimitRev1 = _CdmsLicensedFeatureLimitRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 2, 2, 1, 6),
    _CdmsLicensedFeatureLimitRev1_Type()
)
cdmsLicensedFeatureLimitRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsLicensedFeatureLimitRev1.setStatus("current")
if mibBuilder.loadTexts:
    cdmsLicensedFeatureLimitRev1.setDescription("The limit on this licensed features in terms of number of elements that may be operational with this DMS feature. Limits do not apply to all DMS features; Following are the meaning of negative limits for this field >0 : Feature limit 0 : Unlimited -1 : Feature limit not supported -2 : DONT CARE about feaute limit -3 : DONT KNOW about feature limit")
_CdmsInventory_ObjectIdentity = ObjectIdentity
cdmsInventory = _CdmsInventory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 3)
)
_CdmsInventoryGlobalCounters_ObjectIdentity = ObjectIdentity
cdmsInventoryGlobalCounters = _CdmsInventoryGlobalCounters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 3, 1)
)
_CdmsNumMediaIngestionDevices_Type = Gauge32
_CdmsNumMediaIngestionDevices_Object = MibScalar
cdmsNumMediaIngestionDevices = _CdmsNumMediaIngestionDevices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 3, 1, 1),
    _CdmsNumMediaIngestionDevices_Type()
)
cdmsNumMediaIngestionDevices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumMediaIngestionDevices.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumMediaIngestionDevices.setUnits("Encoders")
if mibBuilder.loadTexts:
    cdmsNumMediaIngestionDevices.setDescription("The number of media ingestion devices managed by this installation of DMS.")
_CdmsNumMediaPlayerDevices_Type = Gauge32
_CdmsNumMediaPlayerDevices_Object = MibScalar
cdmsNumMediaPlayerDevices = _CdmsNumMediaPlayerDevices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 3, 1, 2),
    _CdmsNumMediaPlayerDevices_Type()
)
cdmsNumMediaPlayerDevices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumMediaPlayerDevices.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumMediaPlayerDevices.setUnits("Media Players")
if mibBuilder.loadTexts:
    cdmsNumMediaPlayerDevices.setDescription("The number of media player devices managed by this installation of DMS.")
_CdmsNumVideoPortalDevices_Type = Gauge32
_CdmsNumVideoPortalDevices_Object = MibScalar
cdmsNumVideoPortalDevices = _CdmsNumVideoPortalDevices_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 3, 1, 3),
    _CdmsNumVideoPortalDevices_Type()
)
cdmsNumVideoPortalDevices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumVideoPortalDevices.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumVideoPortalDevices.setUnits("Video Portals")
if mibBuilder.loadTexts:
    cdmsNumVideoPortalDevices.setDescription("The number of video portal devices managed by this installation of DMS.")
_CdmsInventoryTable_Object = MibTable
cdmsInventoryTable = _CdmsInventoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cdmsInventoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cdmsInventoryTable.setDescription("This table lists all the inventory elements currently managed by this installation of DMS.")
_CdmsInventoryEntry_Object = MibTableRow
cdmsInventoryEntry = _CdmsInventoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 3, 2, 1)
)
cdmsInventoryEntry.setIndexNames(
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementType"),
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementId"),
)
if mibBuilder.loadTexts:
    cdmsInventoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdmsInventoryEntry.setDescription("Each entry contains the attributes of one inventory element of DMS.")
_CdmsInventoryElementType_Type = CDmsElementType
_CdmsInventoryElementType_Object = MibTableColumn
cdmsInventoryElementType = _CdmsInventoryElementType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 3, 2, 1, 1),
    _CdmsInventoryElementType_Type()
)
cdmsInventoryElementType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsInventoryElementType.setStatus("current")
if mibBuilder.loadTexts:
    cdmsInventoryElementType.setDescription("The type of the DMS inventory element that this conceptual row corresponds to.")


class _CdmsInventoryElementId_Type(SnmpAdminString):
    """Custom type cdmsInventoryElementId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )


_CdmsInventoryElementId_Type.__name__ = "SnmpAdminString"
_CdmsInventoryElementId_Object = MibTableColumn
cdmsInventoryElementId = _CdmsInventoryElementId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 3, 2, 1, 2),
    _CdmsInventoryElementId_Type()
)
cdmsInventoryElementId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsInventoryElementId.setStatus("current")
if mibBuilder.loadTexts:
    cdmsInventoryElementId.setDescription("The unique identifier of the DMS inventory element that this conceptual row corresponds to. For instance, in case of a media player, this identifier would be the unique symbolic name of the player. In case of a Video Portal instance, this would be the name of the Video Portal instance.")
_CdmsInventoryElementMacAddress_Type = MacAddress
_CdmsInventoryElementMacAddress_Object = MibTableColumn
cdmsInventoryElementMacAddress = _CdmsInventoryElementMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 3, 2, 1, 3),
    _CdmsInventoryElementMacAddress_Type()
)
cdmsInventoryElementMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsInventoryElementMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdmsInventoryElementMacAddress.setDescription("The MAC address of the DMS inventory element. This object may not be supportable for all inventory elements. For an element where the MAC address is not available, the value of this object would be empty.")
_CdmsInventoryElementAddrType_Type = InetAddressType
_CdmsInventoryElementAddrType_Object = MibTableColumn
cdmsInventoryElementAddrType = _CdmsInventoryElementAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 3, 2, 1, 4),
    _CdmsInventoryElementAddrType_Type()
)
cdmsInventoryElementAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsInventoryElementAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdmsInventoryElementAddrType.setDescription("The type of Internet address of the DMS inventory element.")
_CdmsInventoryElementAddress_Type = InetAddress
_CdmsInventoryElementAddress_Object = MibTableColumn
cdmsInventoryElementAddress = _CdmsInventoryElementAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 3, 2, 1, 5),
    _CdmsInventoryElementAddress_Type()
)
cdmsInventoryElementAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsInventoryElementAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdmsInventoryElementAddress.setDescription("The Internet address of the DMS inventory element. The type of this address is determined by the value of 'cdmsInventoryElementAddrType' object.")
_CdmsInventoryElementMetadata_Type = SnmpAdminString
_CdmsInventoryElementMetadata_Object = MibTableColumn
cdmsInventoryElementMetadata = _CdmsInventoryElementMetadata_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 3, 2, 1, 6),
    _CdmsInventoryElementMetadata_Type()
)
cdmsInventoryElementMetadata.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdmsInventoryElementMetadata.setStatus("current")
if mibBuilder.loadTexts:
    cdmsInventoryElementMetadata.setDescription("A meta-data string associated with this inventory element. This information is interpreted by the DMS functional components using inventory elements programmatically within the system.")
_CdmsInventoryElementState_Type = CDmsFunctionalStatus
_CdmsInventoryElementState_Object = MibTableColumn
cdmsInventoryElementState = _CdmsInventoryElementState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 3, 2, 1, 7),
    _CdmsInventoryElementState_Type()
)
cdmsInventoryElementState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdmsInventoryElementState.setStatus("current")
if mibBuilder.loadTexts:
    cdmsInventoryElementState.setDescription("The state of the inventory element corresponding to this conceptual row as seen by the DMS server. Set operations on this object are not supported for all inventory element types. Where it is not supported, the server would yield an error. The effect of setting this object to the value 'initializing' would be to reboot the element corresponding to this conceptual row, if the element type supports this operation.")
_CdmsServers_ObjectIdentity = ObjectIdentity
cdmsServers = _CdmsServers_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 4)
)
_CdmsServerTable_Object = MibTable
cdmsServerTable = _CdmsServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cdmsServerTable.setStatus("current")
if mibBuilder.loadTexts:
    cdmsServerTable.setDescription("This table lists all the external servers used by this installation of DMS.")
_CdmsServerEntry_Object = MibTableRow
cdmsServerEntry = _CdmsServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 4, 1, 1)
)
cdmsServerEntry.setIndexNames(
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsServerType"),
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsServerAddrType"),
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsServerAddress"),
)
if mibBuilder.loadTexts:
    cdmsServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdmsServerEntry.setDescription("Each entry contains the attributes of one external server used by DMS.")
_CdmsServerType_Type = CDmsServerType
_CdmsServerType_Object = MibTableColumn
cdmsServerType = _CdmsServerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 4, 1, 1, 1),
    _CdmsServerType_Type()
)
cdmsServerType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsServerType.setStatus("current")
if mibBuilder.loadTexts:
    cdmsServerType.setDescription("The type of the external server corresponding to this conceptual row used by DMS.")
_CdmsServerAddrType_Type = InetAddressType
_CdmsServerAddrType_Object = MibTableColumn
cdmsServerAddrType = _CdmsServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 4, 1, 1, 2),
    _CdmsServerAddrType_Type()
)
cdmsServerAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdmsServerAddrType.setDescription("The type of Internet address of the external server.")


class _CdmsServerAddress_Type(InetAddress):
    """Custom type cdmsServerAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CdmsServerAddress_Type.__name__ = "InetAddress"
_CdmsServerAddress_Object = MibTableColumn
cdmsServerAddress = _CdmsServerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 4, 1, 1, 3),
    _CdmsServerAddress_Type()
)
cdmsServerAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsServerAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdmsServerAddress.setDescription("The Internet address of the external server. The type of this address is determined by the value of the cdmsServerAddrType object.")
_CdmsServerState_Type = CDmsFunctionalStatus
_CdmsServerState_Object = MibTableColumn
cdmsServerState = _CdmsServerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 4, 1, 1, 4),
    _CdmsServerState_Type()
)
cdmsServerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsServerState.setStatus("current")
if mibBuilder.loadTexts:
    cdmsServerState.setDescription("The state of the external server.")
_CdmsServerStatus_Type = RowStatus
_CdmsServerStatus_Object = MibTableColumn
cdmsServerStatus = _CdmsServerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 4, 1, 1, 5),
    _CdmsServerStatus_Type()
)
cdmsServerStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdmsServerStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdmsServerStatus.setDescription("This object is used to manage creation, deletion and modification of external servers in this table.")
_CdmsDamServices_ObjectIdentity = ObjectIdentity
cdmsDamServices = _CdmsDamServices_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 5)
)
_CdmsDamGlobalCounters_ObjectIdentity = ObjectIdentity
cdmsDamGlobalCounters = _CdmsDamGlobalCounters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 5, 1)
)
_CdmsNumContentElements_Type = Gauge32
_CdmsNumContentElements_Object = MibScalar
cdmsNumContentElements = _CdmsNumContentElements_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 5, 1, 1),
    _CdmsNumContentElements_Type()
)
cdmsNumContentElements.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumContentElements.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumContentElements.setUnits("content elements")
if mibBuilder.loadTexts:
    cdmsNumContentElements.setDescription("The number of content elements in the DMS catalog.")
_CdmsNumAuthenRequestsApproved_Type = Counter64
_CdmsNumAuthenRequestsApproved_Object = MibScalar
cdmsNumAuthenRequestsApproved = _CdmsNumAuthenRequestsApproved_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 5, 1, 2),
    _CdmsNumAuthenRequestsApproved_Type()
)
cdmsNumAuthenRequestsApproved.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumAuthenRequestsApproved.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumAuthenRequestsApproved.setUnits("requests")
if mibBuilder.loadTexts:
    cdmsNumAuthenRequestsApproved.setDescription("The number of user authentication requests approved by DMS since last reboot.")
_CdmsNumAuthenRequestsDeclined_Type = Counter64
_CdmsNumAuthenRequestsDeclined_Object = MibScalar
cdmsNumAuthenRequestsDeclined = _CdmsNumAuthenRequestsDeclined_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 5, 1, 3),
    _CdmsNumAuthenRequestsDeclined_Type()
)
cdmsNumAuthenRequestsDeclined.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumAuthenRequestsDeclined.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumAuthenRequestsDeclined.setUnits("requests")
if mibBuilder.loadTexts:
    cdmsNumAuthenRequestsDeclined.setDescription("The number of user authentication requests declined by DMS since last reboot.")
_CdmsSecurity_ObjectIdentity = ObjectIdentity
cdmsSecurity = _CdmsSecurity_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 6)
)
_CdmsSecurityGlobalCounters_ObjectIdentity = ObjectIdentity
cdmsSecurityGlobalCounters = _CdmsSecurityGlobalCounters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 6, 1)
)
_CdmsNumAuthenRequests_Type = Counter64
_CdmsNumAuthenRequests_Object = MibScalar
cdmsNumAuthenRequests = _CdmsNumAuthenRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 6, 1, 1),
    _CdmsNumAuthenRequests_Type()
)
cdmsNumAuthenRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumAuthenRequests.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumAuthenRequests.setUnits("requests")
if mibBuilder.loadTexts:
    cdmsNumAuthenRequests.setDescription("The number of user authentication requests processed by DMS since last reboot.")
_CdmsSecurityConfiguration_ObjectIdentity = ObjectIdentity
cdmsSecurityConfiguration = _CdmsSecurityConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 6, 2)
)
_CdmsAuthenticationMode_Type = CDmsUserAuthenMethod
_CdmsAuthenticationMode_Object = MibScalar
cdmsAuthenticationMode = _CdmsAuthenticationMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 6, 2, 1),
    _CdmsAuthenticationMode_Type()
)
cdmsAuthenticationMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdmsAuthenticationMode.setStatus("current")
if mibBuilder.loadTexts:
    cdmsAuthenticationMode.setDescription("The mode of authenticating users in use by DMS.")
_CdmsUserGroup_ObjectIdentity = ObjectIdentity
cdmsUserGroup = _CdmsUserGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 7)
)
_CdmsNumUsers_Type = Gauge32
_CdmsNumUsers_Object = MibScalar
cdmsNumUsers = _CdmsNumUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 7, 1),
    _CdmsNumUsers_Type()
)
cdmsNumUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumUsers.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumUsers.setUnits("Users")
if mibBuilder.loadTexts:
    cdmsNumUsers.setDescription("The number of users who have access to this installation of DMS.")
_CdmsNumActiveDmmUsers_Type = Gauge32
_CdmsNumActiveDmmUsers_Object = MibScalar
cdmsNumActiveDmmUsers = _CdmsNumActiveDmmUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 7, 2),
    _CdmsNumActiveDmmUsers_Type()
)
cdmsNumActiveDmmUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumActiveDmmUsers.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumActiveDmmUsers.setUnits("Users")
if mibBuilder.loadTexts:
    cdmsNumActiveDmmUsers.setDescription("The number of users who are logged into DMS administrative appliance.")
_CdmsNumActiveVpUsers_Type = Gauge32
_CdmsNumActiveVpUsers_Object = MibScalar
cdmsNumActiveVpUsers = _CdmsNumActiveVpUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 7, 3),
    _CdmsNumActiveVpUsers_Type()
)
cdmsNumActiveVpUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumActiveVpUsers.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumActiveVpUsers.setUnits("Users")
if mibBuilder.loadTexts:
    cdmsNumActiveVpUsers.setDescription("The number of users who are logged into DMS Video Portal appliance.")
_CdmsLastUserLastChange_Type = DateAndTime
_CdmsLastUserLastChange_Object = MibScalar
cdmsLastUserLastChange = _CdmsLastUserLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 7, 4),
    _CdmsLastUserLastChange_Type()
)
cdmsLastUserLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsLastUserLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cdmsLastUserLastChange.setDescription("The date and time at which the last user was added or deleted.")
_CdmsEvents_ObjectIdentity = ObjectIdentity
cdmsEvents = _CdmsEvents_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 8)
)
_CdmsEventConfiguration_ObjectIdentity = ObjectIdentity
cdmsEventConfiguration = _CdmsEventConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 8, 1)
)
_CdmsEventStatistics_ObjectIdentity = ObjectIdentity
cdmsEventStatistics = _CdmsEventStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 8, 2)
)
_CdmsNumEvents_Type = Counter64
_CdmsNumEvents_Object = MibScalar
cdmsNumEvents = _CdmsNumEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 8, 2, 1),
    _CdmsNumEvents_Type()
)
cdmsNumEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumEvents.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumEvents.setUnits("Events")
if mibBuilder.loadTexts:
    cdmsNumEvents.setDescription("The number of events generated by this installation of DMS since last reboot.")
_CdmsNumEventRate_Type = Gauge32
_CdmsNumEventRate_Object = MibScalar
cdmsNumEventRate = _CdmsNumEventRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 8, 2, 2),
    _CdmsNumEventRate_Type()
)
cdmsNumEventRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumEventRate.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumEventRate.setUnits("Events per minute")
if mibBuilder.loadTexts:
    cdmsNumEventRate.setDescription("The number of events per minute generated by this installation of DMS since last reboot.")
_CdmsNumAlarms_Type = Counter64
_CdmsNumAlarms_Object = MibScalar
cdmsNumAlarms = _CdmsNumAlarms_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 8, 2, 3),
    _CdmsNumAlarms_Type()
)
cdmsNumAlarms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumAlarms.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumAlarms.setUnits("Alarms")
if mibBuilder.loadTexts:
    cdmsNumAlarms.setDescription("The number of events of severity greater than 'warning' ('alarms') generated by this installation of DMS since last reboot.")
_CdmsNumAlarmRate_Type = Gauge32
_CdmsNumAlarmRate_Object = MibScalar
cdmsNumAlarmRate = _CdmsNumAlarmRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 8, 2, 4),
    _CdmsNumAlarmRate_Type()
)
cdmsNumAlarmRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumAlarmRate.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumAlarmRate.setUnits("Alarms per minute")
if mibBuilder.loadTexts:
    cdmsNumAlarmRate.setDescription("The number of alarms per minute generated by this installation of DMS since last reboot.")
_CdmsNumNotifications_Type = Counter64
_CdmsNumNotifications_Object = MibScalar
cdmsNumNotifications = _CdmsNumNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 8, 2, 5),
    _CdmsNumNotifications_Type()
)
cdmsNumNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumNotifications.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumNotifications.setUnits("Notifications")
if mibBuilder.loadTexts:
    cdmsNumNotifications.setDescription("The number of notifications emitted by this installation of DMS since last reboot.")
_CdmsNumNotificationRate_Type = Gauge32
_CdmsNumNotificationRate_Object = MibScalar
cdmsNumNotificationRate = _CdmsNumNotificationRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 8, 2, 6),
    _CdmsNumNotificationRate_Type()
)
cdmsNumNotificationRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsNumNotificationRate.setStatus("current")
if mibBuilder.loadTexts:
    cdmsNumNotificationRate.setUnits("Notifications per minute")
if mibBuilder.loadTexts:
    cdmsNumNotificationRate.setDescription("The number of notifications emitted per minute by this installation of DMS since last reboot.")
_CdmsHa_ObjectIdentity = ObjectIdentity
cdmsHa = _CdmsHa_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10)
)
_CdmsHaClusterInfo_ObjectIdentity = ObjectIdentity
cdmsHaClusterInfo = _CdmsHaClusterInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 1)
)


class _CdmsHaClusterEnabled_Type(TruthValue):
    """Custom type cdmsHaClusterEnabled based on TruthValue"""
    defaultValue = 2


_CdmsHaClusterEnabled_Type.__name__ = "TruthValue"
_CdmsHaClusterEnabled_Object = MibScalar
cdmsHaClusterEnabled = _CdmsHaClusterEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 1, 1),
    _CdmsHaClusterEnabled_Type()
)
cdmsHaClusterEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterEnabled.setDescription("This object indicates if high availability function is enabled in this installation of DMS. The value 'true(1)', indicates that high availability function is enabled. The value 'false(2)', indicates that high availability function is disabled.")


class _CdmsHaClusterName_Type(SnmpAdminString):
    """Custom type cdmsHaClusterName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CdmsHaClusterName_Type.__name__ = "SnmpAdminString"
_CdmsHaClusterName_Object = MibScalar
cdmsHaClusterName = _CdmsHaClusterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 1, 2),
    _CdmsHaClusterName_Type()
)
cdmsHaClusterName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdmsHaClusterName.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterName.setDescription("This human-readable string servers as the administrative label of this DMS cluster.")
_CdmsHaClusterComposition_ObjectIdentity = ObjectIdentity
cdmsHaClusterComposition = _CdmsHaClusterComposition_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2)
)
_CdmsHaDmmCluster_ObjectIdentity = ObjectIdentity
cdmsHaDmmCluster = _CdmsHaDmmCluster_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 1)
)


class _CdmsHaClusterNumTotalDmms_Type(Integer32):
    """Custom type cdmsHaClusterNumTotalDmms based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 10),
    )


_CdmsHaClusterNumTotalDmms_Type.__name__ = "Integer32"
_CdmsHaClusterNumTotalDmms_Object = MibScalar
cdmsHaClusterNumTotalDmms = _CdmsHaClusterNumTotalDmms_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 1, 1),
    _CdmsHaClusterNumTotalDmms_Type()
)
cdmsHaClusterNumTotalDmms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterNumTotalDmms.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterNumTotalDmms.setUnits("Nodes")
if mibBuilder.loadTexts:
    cdmsHaClusterNumTotalDmms.setDescription("This object indicates the total number of DMM nodes in this cluster.")


class _CdmsHaClusterNumActiveDmms_Type(Gauge32):
    """Custom type cdmsHaClusterNumActiveDmms based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CdmsHaClusterNumActiveDmms_Type.__name__ = "Gauge32"
_CdmsHaClusterNumActiveDmms_Object = MibScalar
cdmsHaClusterNumActiveDmms = _CdmsHaClusterNumActiveDmms_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 1, 2),
    _CdmsHaClusterNumActiveDmms_Type()
)
cdmsHaClusterNumActiveDmms.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterNumActiveDmms.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterNumActiveDmms.setUnits("Nodes")
if mibBuilder.loadTexts:
    cdmsHaClusterNumActiveDmms.setDescription("This object indicates the total number of DMM nodes in this cluster which are in active state.")
_CdmsHaClusterDmmVipType_Type = InetAddressType
_CdmsHaClusterDmmVipType_Object = MibScalar
cdmsHaClusterDmmVipType = _CdmsHaClusterDmmVipType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 1, 3),
    _CdmsHaClusterDmmVipType_Type()
)
cdmsHaClusterDmmVipType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterDmmVipType.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterDmmVipType.setDescription("The type of the Virtual Internet Protocol address of the DMM cluster of this DMS cluster.")
_CdmsHaClusterDmmVip_Type = InetAddress
_CdmsHaClusterDmmVip_Object = MibScalar
cdmsHaClusterDmmVip = _CdmsHaClusterDmmVip_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 1, 4),
    _CdmsHaClusterDmmVip_Type()
)
cdmsHaClusterDmmVip.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterDmmVip.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterDmmVip.setDescription("The value of the virtual address of the DMM cluster. The type of this address is determined by the value of 'cdmsHaClusterDmmVipType'.")
_CdmsHaDmmClusterMemberTable_Object = MibTable
cdmsHaDmmClusterMemberTable = _CdmsHaDmmClusterMemberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 1, 5)
)
if mibBuilder.loadTexts:
    cdmsHaDmmClusterMemberTable.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaDmmClusterMemberTable.setDescription("This table lists the membership of the DMM cluster in this DMS cluster. Each conceptual row in this table represents an instance of DMM node in the DMM cluster. Rows in this table are created by the agent when the DMM cluster is configured.")
_CdmsHaDmmClusterMemberEntry_Object = MibTableRow
cdmsHaDmmClusterMemberEntry = _CdmsHaDmmClusterMemberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 1, 5, 1)
)
cdmsHaDmmClusterMemberEntry.setIndexNames(
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaDmmClusterMemberAddrType"),
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaDmmClusterMemberAddress"),
)
if mibBuilder.loadTexts:
    cdmsHaDmmClusterMemberEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaDmmClusterMemberEntry.setDescription("An entry (conceptual row) in the 'cdmsHaDmmClusterMemberTable' describes one DMM node in the membership of the DMM cluster.")
_CdmsHaDmmClusterMemberAddrType_Type = InetAddressType
_CdmsHaDmmClusterMemberAddrType_Object = MibTableColumn
cdmsHaDmmClusterMemberAddrType = _CdmsHaDmmClusterMemberAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 1, 5, 1, 1),
    _CdmsHaDmmClusterMemberAddrType_Type()
)
cdmsHaDmmClusterMemberAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsHaDmmClusterMemberAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaDmmClusterMemberAddrType.setDescription("This object specifies the type of the actual network address of DMM node represented by the corresponding instance identifier 'cdmsHaDmmClusterMemberAddress').")
_CdmsHaDmmClusterMemberAddress_Type = InetAddress
_CdmsHaDmmClusterMemberAddress_Object = MibTableColumn
cdmsHaDmmClusterMemberAddress = _CdmsHaDmmClusterMemberAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 1, 5, 1, 2),
    _CdmsHaDmmClusterMemberAddress_Type()
)
cdmsHaDmmClusterMemberAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsHaDmmClusterMemberAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaDmmClusterMemberAddress.setDescription("The actual network address of the DMM node corresponding to this conceptual row. The type of address of an instance of this object is determined by the value of the corresponding instance of 'cdmsHaDmmClusterMemberAddrType'.")
_CdmsHaDmmClusterMemberIsPrimary_Type = TruthValue
_CdmsHaDmmClusterMemberIsPrimary_Object = MibTableColumn
cdmsHaDmmClusterMemberIsPrimary = _CdmsHaDmmClusterMemberIsPrimary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 1, 5, 1, 3),
    _CdmsHaDmmClusterMemberIsPrimary_Type()
)
cdmsHaDmmClusterMemberIsPrimary.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaDmmClusterMemberIsPrimary.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaDmmClusterMemberIsPrimary.setDescription("This object indicates if the DMM node corresponding to this conceptual row is 'primary'. A node in a cluster is considered 'primary' if: a) the cluster services are preferred to be implemented on the node b) if the node acts as a management interface to the cluster. Otherwise, the node is considered 'secondary'. The value 'true(1)', indicates that the DMM is primary. The value 'false(2)', indicates that the DMM is secondary.")
_CdmsHaDmmClusterMemberOperState_Type = CDmsFunctionalStatus
_CdmsHaDmmClusterMemberOperState_Object = MibTableColumn
cdmsHaDmmClusterMemberOperState = _CdmsHaDmmClusterMemberOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 1, 5, 1, 4),
    _CdmsHaDmmClusterMemberOperState_Type()
)
cdmsHaDmmClusterMemberOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaDmmClusterMemberOperState.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaDmmClusterMemberOperState.setDescription("This object indicates the operational state of the DMM node corresponding to this conceptual row.")
_CdmsHaVpCluster_ObjectIdentity = ObjectIdentity
cdmsHaVpCluster = _CdmsHaVpCluster_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 2)
)


class _CdmsHaVpClusterNumClusters_Type(Integer32):
    """Custom type cdmsHaVpClusterNumClusters based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 50),
    )


_CdmsHaVpClusterNumClusters_Type.__name__ = "Integer32"
_CdmsHaVpClusterNumClusters_Object = MibScalar
cdmsHaVpClusterNumClusters = _CdmsHaVpClusterNumClusters_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 2, 1),
    _CdmsHaVpClusterNumClusters_Type()
)
cdmsHaVpClusterNumClusters.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaVpClusterNumClusters.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaVpClusterNumClusters.setDescription("This object indicates the number of Video Portal Clusters comprising this DMS cluster.")
_CdmsHaVpClusterMemberTable_Object = MibTable
cdmsHaVpClusterMemberTable = _CdmsHaVpClusterMemberTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 2, 2)
)
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberTable.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberTable.setDescription("This table serves the dual purpose of enumerating the various video portal clusters in this installation as well as listing the member video portal nodes in each video portal cluster. Entries in this table are created by the agent when the cluster is configured.")
_CdmsHaVpClusterMemberEntry_Object = MibTableRow
cdmsHaVpClusterMemberEntry = _CdmsHaVpClusterMemberEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 2, 2, 1)
)
cdmsHaVpClusterMemberEntry.setIndexNames(
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaVpClusterMemberClusterName"),
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaVpClusterMemberVipType"),
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaVpClusterMemberVip"),
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaVpClusterMemberAddrType"),
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaVpClusterMemberAddress"),
)
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberEntry.setDescription("An entry (conceptual row) in the cdmsHaVpClusterMemberTable. Each entry in this table represents a VP node that belongs to this VP cluster. This table is read-only; the agent creates the necessary rows when the cluster is configured and deletion of rows is not permitted.")


class _CdmsHaVpClusterMemberClusterName_Type(SnmpAdminString):
    """Custom type cdmsHaVpClusterMemberClusterName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CdmsHaVpClusterMemberClusterName_Type.__name__ = "SnmpAdminString"
_CdmsHaVpClusterMemberClusterName_Object = MibTableColumn
cdmsHaVpClusterMemberClusterName = _CdmsHaVpClusterMemberClusterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 2, 2, 1, 1),
    _CdmsHaVpClusterMemberClusterName_Type()
)
cdmsHaVpClusterMemberClusterName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberClusterName.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberClusterName.setDescription("This object specifies a human-readable administrative name of the video portal cluster corresponding to this conceptual row.")
_CdmsHaVpClusterMemberVipType_Type = InetAddressType
_CdmsHaVpClusterMemberVipType_Object = MibTableColumn
cdmsHaVpClusterMemberVipType = _CdmsHaVpClusterMemberVipType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 2, 2, 1, 2),
    _CdmsHaVpClusterMemberVipType_Type()
)
cdmsHaVpClusterMemberVipType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberVipType.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberVipType.setDescription("This object specifies the type of the virtual IP address of the video portal cluster represented by the corresponding instance identifier 'cdmsHaVpClusterMemberVip'.")
_CdmsHaVpClusterMemberVip_Type = InetAddress
_CdmsHaVpClusterMemberVip_Object = MibTableColumn
cdmsHaVpClusterMemberVip = _CdmsHaVpClusterMemberVip_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 2, 2, 1, 3),
    _CdmsHaVpClusterMemberVip_Type()
)
cdmsHaVpClusterMemberVip.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberVip.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberVip.setDescription("The virtual IP address of the video portal cluster represented by this conceptual row. The type of address of an instance of this object is determined by the value of the corresponding instance of 'cdmHaVpClusterMemberVipType'.")
_CdmsHaVpClusterMemberAddrType_Type = InetAddressType
_CdmsHaVpClusterMemberAddrType_Object = MibTableColumn
cdmsHaVpClusterMemberAddrType = _CdmsHaVpClusterMemberAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 2, 2, 1, 4),
    _CdmsHaVpClusterMemberAddrType_Type()
)
cdmsHaVpClusterMemberAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberAddrType.setDescription("This object specifies the actual IP address of the video portal node represented by the corresponding instance identifier 'cdmsHaVpClusterMemberAddress'.")
_CdmsHaVpClusterMemberAddress_Type = InetAddress
_CdmsHaVpClusterMemberAddress_Object = MibTableColumn
cdmsHaVpClusterMemberAddress = _CdmsHaVpClusterMemberAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 2, 2, 1, 5),
    _CdmsHaVpClusterMemberAddress_Type()
)
cdmsHaVpClusterMemberAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberAddress.setDescription("The actual IP address of the video portal represented by this conceptual row. The type of address of an instance of this object is determined by the value of the corresponding instance of 'cdmHaVpClusterMemberAddrType'.")
_CdmsHaVpClusterMemberIsPrimary_Type = TruthValue
_CdmsHaVpClusterMemberIsPrimary_Object = MibTableColumn
cdmsHaVpClusterMemberIsPrimary = _CdmsHaVpClusterMemberIsPrimary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 2, 2, 1, 6),
    _CdmsHaVpClusterMemberIsPrimary_Type()
)
cdmsHaVpClusterMemberIsPrimary.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberIsPrimary.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberIsPrimary.setDescription("This object indicates if the DMM node corresponding to this conceptual row is 'primary'. A node in a cluster is considered 'primary' if: a) the cluster services are preferred to be implemented on the node b) if the node acts as a management interface to the cluster. Otherwise, the node is considered 'secondary'. The value 'true(1)', indicates that the VP is primary. The value 'false(2)', indicates that the VP is secondary.")
_CdmsHaVpClusterMemberOperState_Type = CDmsFunctionalStatus
_CdmsHaVpClusterMemberOperState_Object = MibTableColumn
cdmsHaVpClusterMemberOperState = _CdmsHaVpClusterMemberOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 2, 2, 2, 1, 7),
    _CdmsHaVpClusterMemberOperState_Type()
)
cdmsHaVpClusterMemberOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberOperState.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaVpClusterMemberOperState.setDescription("This object indicates the operational state of the VP node corresponding to this conceptual row.")
_CdmsHaClusterStatus_ObjectIdentity = ObjectIdentity
cdmsHaClusterStatus = _CdmsHaClusterStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3)
)
_CdmsHaClusterLastDmmStatusChangeTime_Type = DateAndTime
_CdmsHaClusterLastDmmStatusChangeTime_Object = MibScalar
cdmsHaClusterLastDmmStatusChangeTime = _CdmsHaClusterLastDmmStatusChangeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 1),
    _CdmsHaClusterLastDmmStatusChangeTime_Type()
)
cdmsHaClusterLastDmmStatusChangeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterLastDmmStatusChangeTime.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterLastDmmStatusChangeTime.setDescription("The time-stamp of the most recent occurrence of the status change of a DMM node in this cluster. A status change is defined as a transition in the value of the object 'cdmsHaDmmClusterMemberOperState'.")
_CdmsHaClusterLastDmmStatusChangeAddrType_Type = InetAddressType
_CdmsHaClusterLastDmmStatusChangeAddrType_Object = MibScalar
cdmsHaClusterLastDmmStatusChangeAddrType = _CdmsHaClusterLastDmmStatusChangeAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 2),
    _CdmsHaClusterLastDmmStatusChangeAddrType_Type()
)
cdmsHaClusterLastDmmStatusChangeAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterLastDmmStatusChangeAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterLastDmmStatusChangeAddrType.setDescription("This object indicates the type of the network address of the DMM node which changed status most recently in this cluster (represented by the value of 'cdmsHaClusterLastDmmStatusChangeAddress' object). A status change is defined as a transition in the value of the object 'cdmsHaDmmClusterMemberOperState'.")
_CdmsHaClusterLastDmmStatusChangeAddress_Type = InetAddress
_CdmsHaClusterLastDmmStatusChangeAddress_Object = MibScalar
cdmsHaClusterLastDmmStatusChangeAddress = _CdmsHaClusterLastDmmStatusChangeAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 3),
    _CdmsHaClusterLastDmmStatusChangeAddress_Type()
)
cdmsHaClusterLastDmmStatusChangeAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterLastDmmStatusChangeAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterLastDmmStatusChangeAddress.setDescription("The network address of the DMM node which changed status most recently in this cluster. The type of address of an instance of this object is determined by the value of the corresponding instance of 'cdmsHaClusterLastDmmStatusChangeAddrType' object.")
_CdmsHaClusterLastVpStatusChangeTime_Type = DateAndTime
_CdmsHaClusterLastVpStatusChangeTime_Object = MibScalar
cdmsHaClusterLastVpStatusChangeTime = _CdmsHaClusterLastVpStatusChangeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 4),
    _CdmsHaClusterLastVpStatusChangeTime_Type()
)
cdmsHaClusterLastVpStatusChangeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterLastVpStatusChangeTime.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterLastVpStatusChangeTime.setDescription("The time-stamp of the most recent occurrence of the status change of a video portal node in this cluster. A status change is defined as a transition in the value of the object 'cdmsHaVpClusterMemberOperState'.")


class _CdmsHaClusterLastVpStatusChangeCluster_Type(SnmpAdminString):
    """Custom type cdmsHaClusterLastVpStatusChangeCluster based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CdmsHaClusterLastVpStatusChangeCluster_Type.__name__ = "SnmpAdminString"
_CdmsHaClusterLastVpStatusChangeCluster_Object = MibScalar
cdmsHaClusterLastVpStatusChangeCluster = _CdmsHaClusterLastVpStatusChangeCluster_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 5),
    _CdmsHaClusterLastVpStatusChangeCluster_Type()
)
cdmsHaClusterLastVpStatusChangeCluster.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterLastVpStatusChangeCluster.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterLastVpStatusChangeCluster.setDescription("The administrative label of the video portal cluster in which a video portal node changed its state most recently.")
_CdmsHaClusterLastStatusChangeVpAddrType_Type = InetAddressType
_CdmsHaClusterLastStatusChangeVpAddrType_Object = MibScalar
cdmsHaClusterLastStatusChangeVpAddrType = _CdmsHaClusterLastStatusChangeVpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 6),
    _CdmsHaClusterLastStatusChangeVpAddrType_Type()
)
cdmsHaClusterLastStatusChangeVpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterLastStatusChangeVpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterLastStatusChangeVpAddrType.setDescription("This object indicates the type of the network address of the VP node which changed status most recently in this cluster (represented by the value of 'cdmsHaClusterLastVpStatusChangeAddress' object). A status change is defined as a transition in the value of the object 'cdmsHaVpClusterMemberOperState'.")
_CdmsHaClusterLastVpStatusChangeVpAddress_Type = InetAddress
_CdmsHaClusterLastVpStatusChangeVpAddress_Object = MibScalar
cdmsHaClusterLastVpStatusChangeVpAddress = _CdmsHaClusterLastVpStatusChangeVpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 7),
    _CdmsHaClusterLastVpStatusChangeVpAddress_Type()
)
cdmsHaClusterLastVpStatusChangeVpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterLastVpStatusChangeVpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterLastVpStatusChangeVpAddress.setDescription("The network address of the video portal node which changed status most recently in this cluster. The type of address of an instance of this object is determined by the value of the corresponding instance of 'cdmsHaClusterLastVpStatusChangeAddrType' object.")
_CdmsHaClusterStatusHistory_ObjectIdentity = ObjectIdentity
cdmsHaClusterStatusHistory = _CdmsHaClusterStatusHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 8)
)


class _CdmsHaClusterHistoryMaxRecords_Type(Integer32):
    """Custom type cdmsHaClusterHistoryMaxRecords based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CdmsHaClusterHistoryMaxRecords_Type.__name__ = "Integer32"
_CdmsHaClusterHistoryMaxRecords_Object = MibScalar
cdmsHaClusterHistoryMaxRecords = _CdmsHaClusterHistoryMaxRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 8, 1),
    _CdmsHaClusterHistoryMaxRecords_Type()
)
cdmsHaClusterHistoryMaxRecords.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdmsHaClusterHistoryMaxRecords.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterHistoryMaxRecords.setDescription("This object specifies the maximum number of history records pertaining to DMS Cluster history that would be maintained in the table 'cdmsHaClusterHistoryTable'.")
_CdmsHaClusterHistoryTable_Object = MibTable
cdmsHaClusterHistoryTable = _CdmsHaClusterHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 8, 2)
)
if mibBuilder.loadTexts:
    cdmsHaClusterHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterHistoryTable.setDescription("This table contains the chronological record of all the DMS cluster events and their attributes that occurred in the manager DMS cluster since the last re-initialization of this device. When the number of entries in this table exceeds the value of object 'cdmsHaClusterHistoryMaxRecords', the older entries will be purged.")
_CdmsHaClusterHistoryEntry_Object = MibTableRow
cdmsHaClusterHistoryEntry = _CdmsHaClusterHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 8, 2, 1)
)
cdmsHaClusterHistoryEntry.setIndexNames(
    (0, "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistId"),
)
if mibBuilder.loadTexts:
    cdmsHaClusterHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterHistoryEntry.setDescription("An entry (conceptual row) contains the record of a single DMS cluster event.")


class _CdmsHaClusterHistId_Type(Integer32):
    """Custom type cdmsHaClusterHistId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CdmsHaClusterHistId_Type.__name__ = "Integer32"
_CdmsHaClusterHistId_Object = MibTableColumn
cdmsHaClusterHistId = _CdmsHaClusterHistId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 8, 2, 1, 1),
    _CdmsHaClusterHistId_Type()
)
cdmsHaClusterHistId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdmsHaClusterHistId.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterHistId.setDescription("This object uniquely identifies an entry in the cluster history.")
_CdmsHaClusterHistTimestamp_Type = TimeStamp
_CdmsHaClusterHistTimestamp_Object = MibTableColumn
cdmsHaClusterHistTimestamp = _CdmsHaClusterHistTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 8, 2, 1, 2),
    _CdmsHaClusterHistTimestamp_Type()
)
cdmsHaClusterHistTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterHistTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterHistTimestamp.setDescription("The value of sysUpTime when the cluster event corresponding to this conceptual row occurred.")


class _CdmsHaClusterHistClusterName_Type(SnmpAdminString):
    """Custom type cdmsHaClusterHistClusterName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CdmsHaClusterHistClusterName_Type.__name__ = "SnmpAdminString"
_CdmsHaClusterHistClusterName_Object = MibTableColumn
cdmsHaClusterHistClusterName = _CdmsHaClusterHistClusterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 8, 2, 1, 3),
    _CdmsHaClusterHistClusterName_Type()
)
cdmsHaClusterHistClusterName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterHistClusterName.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterHistClusterName.setDescription("The name of the DMS cluster in which the cluster event corresponding to this conceptual row occurred.")
_CdmsHaClusterHistNodeType_Type = CDmsElementType
_CdmsHaClusterHistNodeType_Object = MibTableColumn
cdmsHaClusterHistNodeType = _CdmsHaClusterHistNodeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 8, 2, 1, 4),
    _CdmsHaClusterHistNodeType_Type()
)
cdmsHaClusterHistNodeType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterHistNodeType.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterHistNodeType.setDescription("The type of the DMS node in which the cluster event corresponding to this conceptual row occurred, if this event pertains to a node in the cluster. If this event does not pertain to a node, the value of this column is undefined.")
_CdmsHaClusterHistNodeNewStatus_Type = CDmsFunctionalStatus
_CdmsHaClusterHistNodeNewStatus_Object = MibTableColumn
cdmsHaClusterHistNodeNewStatus = _CdmsHaClusterHistNodeNewStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 8, 2, 1, 5),
    _CdmsHaClusterHistNodeNewStatus_Type()
)
cdmsHaClusterHistNodeNewStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterHistNodeNewStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterHistNodeNewStatus.setDescription("If the cluster event corresponding to this conceptual row is a cluster node event, then this object identifies the new state of the cluster node identified by 'cdmsHaClusterHistNodeAddr' after this event.")
_CdmsHaClusterHistNodeAddrType_Type = InetAddressType
_CdmsHaClusterHistNodeAddrType_Object = MibTableColumn
cdmsHaClusterHistNodeAddrType = _CdmsHaClusterHistNodeAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 8, 2, 1, 6),
    _CdmsHaClusterHistNodeAddrType_Type()
)
cdmsHaClusterHistNodeAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterHistNodeAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterHistNodeAddrType.setDescription("This object indicates the type of network address of the node (represented by the value of the corresponding instance of 'cdmsHaClusterHistNodeAddr') to which the cluster event pertains.")
_CdmsHaClusterHistNodeAddr_Type = InetAddress
_CdmsHaClusterHistNodeAddr_Object = MibTableColumn
cdmsHaClusterHistNodeAddr = _CdmsHaClusterHistNodeAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 10, 3, 8, 2, 1, 7),
    _CdmsHaClusterHistNodeAddr_Type()
)
cdmsHaClusterHistNodeAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdmsHaClusterHistNodeAddr.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterHistNodeAddr.setDescription("The address of the node to which the cluster event corresponding to this conceptual row pertains. The type of address of an instance of this object is determined by the value of the corresponding instance of 'cdmsHaClusterHistNodeAddrType' object.")
_CdmsNotifControl_ObjectIdentity = ObjectIdentity
cdmsNotifControl = _CdmsNotifControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 13)
)


class _CdmsMediaPlayerRegisteredEnable_Type(TruthValue):
    """Custom type cdmsMediaPlayerRegisteredEnable based on TruthValue"""
    defaultValue = 2


_CdmsMediaPlayerRegisteredEnable_Type.__name__ = "TruthValue"
_CdmsMediaPlayerRegisteredEnable_Object = MibScalar
cdmsMediaPlayerRegisteredEnable = _CdmsMediaPlayerRegisteredEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 13, 1),
    _CdmsMediaPlayerRegisteredEnable_Type()
)
cdmsMediaPlayerRegisteredEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdmsMediaPlayerRegisteredEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdmsMediaPlayerRegisteredEnable.setDescription("This object defines the administrative state of sending the 'ciscoDmsMediaPlayerRegistered' notification to signal the fact that a digital media player which was shutdown is now operational.")


class _CdmsMediaPlayerUpEnable_Type(TruthValue):
    """Custom type cdmsMediaPlayerUpEnable based on TruthValue"""
    defaultValue = 2


_CdmsMediaPlayerUpEnable_Type.__name__ = "TruthValue"
_CdmsMediaPlayerUpEnable_Object = MibScalar
cdmsMediaPlayerUpEnable = _CdmsMediaPlayerUpEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 13, 2),
    _CdmsMediaPlayerUpEnable_Type()
)
cdmsMediaPlayerUpEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdmsMediaPlayerUpEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdmsMediaPlayerUpEnable.setDescription("This object specifies the administrative state of sending the 'ciscoDmsMediaPlayerUp' notification to signal the fact that a digital media player which is registered with this installation of DMS has become operational.")


class _CdmsMediaPlayerDownEnable_Type(TruthValue):
    """Custom type cdmsMediaPlayerDownEnable based on TruthValue"""
    defaultValue = 2


_CdmsMediaPlayerDownEnable_Type.__name__ = "TruthValue"
_CdmsMediaPlayerDownEnable_Object = MibScalar
cdmsMediaPlayerDownEnable = _CdmsMediaPlayerDownEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 13, 3),
    _CdmsMediaPlayerDownEnable_Type()
)
cdmsMediaPlayerDownEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdmsMediaPlayerDownEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdmsMediaPlayerDownEnable.setDescription("This object specifies the administrative state of sending the 'ciscoDmsMediaPlayerDown' notification to signal the fact that a digital media player which was operational and is registered with this installation of DMS is now shutdown.")


class _CdmsMediaPlayerAddrTakenEnable_Type(TruthValue):
    """Custom type cdmsMediaPlayerAddrTakenEnable based on TruthValue"""
    defaultValue = 2


_CdmsMediaPlayerAddrTakenEnable_Type.__name__ = "TruthValue"
_CdmsMediaPlayerAddrTakenEnable_Object = MibScalar
cdmsMediaPlayerAddrTakenEnable = _CdmsMediaPlayerAddrTakenEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 13, 4),
    _CdmsMediaPlayerAddrTakenEnable_Type()
)
cdmsMediaPlayerAddrTakenEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdmsMediaPlayerAddrTakenEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdmsMediaPlayerAddrTakenEnable.setDescription("This object specifies the administrative state of sending the 'ciscoDmsMediaPlayerAddrTaken' notification to signal the fact that the IP address assigned to a managed digital media player has been acquired by another media player.")


class _CdmsHaClusterNodeUpEnable_Type(TruthValue):
    """Custom type cdmsHaClusterNodeUpEnable based on TruthValue"""
    defaultValue = 2


_CdmsHaClusterNodeUpEnable_Type.__name__ = "TruthValue"
_CdmsHaClusterNodeUpEnable_Object = MibScalar
cdmsHaClusterNodeUpEnable = _CdmsHaClusterNodeUpEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 13, 5),
    _CdmsHaClusterNodeUpEnable_Type()
)
cdmsHaClusterNodeUpEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdmsHaClusterNodeUpEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterNodeUpEnable.setDescription("This object specifies the administrative state of sending the 'ciscoDmsHaClusterNodeUp' notification to signal the fact that a component in a DMS cluster has transitioned to active state.")


class _CdmsHaClusterNodeDownEnable_Type(TruthValue):
    """Custom type cdmsHaClusterNodeDownEnable based on TruthValue"""
    defaultValue = 2


_CdmsHaClusterNodeDownEnable_Type.__name__ = "TruthValue"
_CdmsHaClusterNodeDownEnable_Object = MibScalar
cdmsHaClusterNodeDownEnable = _CdmsHaClusterNodeDownEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 13, 6),
    _CdmsHaClusterNodeDownEnable_Type()
)
cdmsHaClusterNodeDownEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdmsHaClusterNodeDownEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterNodeDownEnable.setDescription("This object specifies the administrative state of sending the 'ciscoDmsHaClusterNodeDown' notification to signal the fact that a component in a DMS cluster has transitioned to inactive state.")


class _CdmsHaClusterConfigChangeEnable_Type(TruthValue):
    """Custom type cdmsHaClusterConfigChangeEnable based on TruthValue"""
    defaultValue = 2


_CdmsHaClusterConfigChangeEnable_Type.__name__ = "TruthValue"
_CdmsHaClusterConfigChangeEnable_Object = MibScalar
cdmsHaClusterConfigChangeEnable = _CdmsHaClusterConfigChangeEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 1, 13, 7),
    _CdmsHaClusterConfigChangeEnable_Type()
)
cdmsHaClusterConfigChangeEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdmsHaClusterConfigChangeEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdmsHaClusterConfigChangeEnable.setDescription("This object specifies the administrative state of sending the 'ciscoDmsHaClusterConfigChange' notification to signal the fact that the configuration of the managed DMS cluster has changed.")
_CiscoDmsMonitorMIBConform_ObjectIdentity = ObjectIdentity
ciscoDmsMonitorMIBConform = _CiscoDmsMonitorMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2)
)
_CiscoDmsMonitorMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDmsMonitorMIBCompliances = _CiscoDmsMonitorMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 1)
)
_CiscoDmsMonitorMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDmsMonitorMIBGroups = _CiscoDmsMonitorMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2)
)

# Managed Objects groups

ciscoDmsSystemGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 1)
)
ciscoDmsSystemGroup.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsMajorVersion"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsMinorVersion"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsPatchVersion"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsAdministrator"))
)
if mibBuilder.loadTexts:
    ciscoDmsSystemGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDmsSystemGroup.setDescription("A collection of objects that provides information about DMS system parameters.")

ciscoDmsFeatureGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 2)
)
ciscoDmsFeatureGroup.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsLicensableFeatures"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsLicensedFeatures"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsLastLicenseUpdate"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsLicensedFeatureLimit"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsLicensedFeatureDescription"))
)
if mibBuilder.loadTexts:
    ciscoDmsFeatureGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDmsFeatureGroup.setDescription("A collection of objects that provides information about DMS licensed features.")

ciscoDmsFeatureAdvancedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 3)
)
ciscoDmsFeatureAdvancedGroup.setObjects(
    ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsLicensedFeatureInstallDate")
)
if mibBuilder.loadTexts:
    ciscoDmsFeatureAdvancedGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDmsFeatureAdvancedGroup.setDescription("A collection of objects that provides information about DMS advanced licensed features.")

ciscoDmsInventoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 4)
)
ciscoDmsInventoryGroup.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumMediaIngestionDevices"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumMediaPlayerDevices"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumVideoPortalDevices"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementMacAddress"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementAddrType"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementAddress"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementMetadata"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementState"))
)
if mibBuilder.loadTexts:
    ciscoDmsInventoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDmsInventoryGroup.setDescription("A collection of objects that provides information about DMS inventory.")

ciscoDmsServerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 5)
)
ciscoDmsServerGroup.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsServerState"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsServerStatus"))
)
if mibBuilder.loadTexts:
    ciscoDmsServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDmsServerGroup.setDescription("A collection of objects that provides information about DMS external servers.")

ciscoDamGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 6)
)
ciscoDamGroup.setObjects(
    ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumContentElements")
)
if mibBuilder.loadTexts:
    ciscoDamGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDamGroup.setDescription("A collection of objects that provides information about DMS group.")

ciscoDmsSecurityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 7)
)
ciscoDmsSecurityGroup.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumAuthenRequests"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumAuthenRequestsApproved"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumAuthenRequestsDeclined"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsAuthenticationMode"))
)
if mibBuilder.loadTexts:
    ciscoDmsSecurityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDmsSecurityGroup.setDescription("A collection of objects that provides information about DMS security.")

ciscoDmsUserGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 8)
)
ciscoDmsUserGroup.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumUsers"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumActiveDmmUsers"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumActiveVpUsers"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsLastUserLastChange"))
)
if mibBuilder.loadTexts:
    ciscoDmsUserGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDmsUserGroup.setDescription("A collection of objects that provides information about DMS users and user groups.")

ciscoDmsEventGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 9)
)
ciscoDmsEventGroup.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumEvents"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumEventRate"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumAlarms"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumAlarmRate"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumNotifications"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumNotificationRate"))
)
if mibBuilder.loadTexts:
    ciscoDmsEventGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDmsEventGroup.setDescription("A collection of objects that provides information about DMS events.")

ciscoDmsNotificationCntlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 10)
)
ciscoDmsNotificationCntlGroup.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsMediaPlayerRegisteredEnable"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsMediaPlayerUpEnable"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsMediaPlayerDownEnable"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsMediaPlayerAddrTakenEnable"))
)
if mibBuilder.loadTexts:
    ciscoDmsNotificationCntlGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoDmsNotificationCntlGroup.setDescription("A collection of objects that provides information about DMS notification control.")

ciscoDmsHaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 13)
)
ciscoDmsHaGroup.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterNodeUpEnable"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterNodeDownEnable"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterConfigChangeEnable"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterEnabled"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterName"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterNumTotalDmms"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterNumActiveDmms"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterDmmVipType"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterDmmVip"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaDmmClusterMemberIsPrimary"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaDmmClusterMemberOperState"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaVpClusterNumClusters"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaVpClusterMemberIsPrimary"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaVpClusterMemberOperState"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterLastDmmStatusChangeTime"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterLastDmmStatusChangeAddrType"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterLastDmmStatusChangeAddress"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterLastVpStatusChangeTime"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterLastVpStatusChangeCluster"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterLastStatusChangeVpAddrType"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterLastVpStatusChangeVpAddress"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistoryMaxRecords"))
)
if mibBuilder.loadTexts:
    ciscoDmsHaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDmsHaGroup.setDescription("Collection of MIB objects that must be implemented to support management of DMS HA feature.")

ciscoDmsHaAdvancedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 14)
)
ciscoDmsHaAdvancedGroup.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistTimestamp"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistClusterName"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistNodeType"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistNodeNewStatus"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistNodeAddrType"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistNodeAddr"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistoryMaxRecords"))
)
if mibBuilder.loadTexts:
    ciscoDmsHaAdvancedGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDmsHaAdvancedGroup.setDescription("Collection of MIB objects that must be implemented to support advanced management of DMS HA feature. This group is optional.")

ciscoDmsNotificationCntlGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 15)
)
ciscoDmsNotificationCntlGroupRev1.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsMediaPlayerRegisteredEnable"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsMediaPlayerUpEnable"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsMediaPlayerDownEnable"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsMediaPlayerAddrTakenEnable"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterNodeUpEnable"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterNodeDownEnable"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterConfigChangeEnable"))
)
if mibBuilder.loadTexts:
    ciscoDmsNotificationCntlGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDmsNotificationCntlGroupRev1.setDescription("A collection of objects that provides information about DMS notification control. This revision adds support for High Availability (HA).")


# Notification objects

ciscoDmsMediaPlayerRegistered = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 0, 1)
)
ciscoDmsMediaPlayerRegistered.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumMediaPlayerDevices"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementMacAddress"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementAddrType"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementAddress"))
)
if mibBuilder.loadTexts:
    ciscoDmsMediaPlayerRegistered.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDmsMediaPlayerRegistered.setDescription("This notification is generated when a media player is registered into this installation of DMS.")

ciscoDmsMediaPlayerUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 0, 2)
)
ciscoDmsMediaPlayerUp.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumMediaPlayerDevices"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementMacAddress"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementAddrType"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementAddress"))
)
if mibBuilder.loadTexts:
    ciscoDmsMediaPlayerUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDmsMediaPlayerUp.setDescription("This notification is generated when a media player which is registered with DMS becomes operational.")

ciscoDmsMediaPlayerDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 0, 3)
)
ciscoDmsMediaPlayerDown.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsNumMediaPlayerDevices"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementAddrType"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementAddress"))
)
if mibBuilder.loadTexts:
    ciscoDmsMediaPlayerDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDmsMediaPlayerDown.setDescription("This notification is generated when a media player which is registered with DMS and which was operational is shutdown.")

ciscoDmsMediaPlayerAddrTaken = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 0, 4)
)
ciscoDmsMediaPlayerAddrTaken.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementAddrType"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsInventoryElementAddress"))
)
if mibBuilder.loadTexts:
    ciscoDmsMediaPlayerAddrTaken.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDmsMediaPlayerAddrTaken.setDescription("This notification is generated when it is detected that the network address of a media player is taken by a different media player.")

ciscoDmsHaClusterNodeUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 0, 5)
)
ciscoDmsHaClusterNodeUp.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistClusterName"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistNodeType"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistNodeAddrType"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistNodeAddr"))
)
if mibBuilder.loadTexts:
    ciscoDmsHaClusterNodeUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDmsHaClusterNodeUp.setDescription("This notification is generated when it is detected that a node in a managed DMS cluster has transitioned to active state, that is, the value of the object 'cdmsHaDmmClusterMemberOperState' or 'cdmsHaVpClusterMemberOperState' has transitioned to 'active'. This object specifies the administrative state of sending the 'ciscoDmsHaClusterNodeDown' notification to signal the fact that a component in a DMS cluster has transitioned to inactive state.")

ciscoDmsHaClusterNodeDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 0, 6)
)
ciscoDmsHaClusterNodeDown.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistClusterName"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistNodeType"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistNodeAddrType"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistNodeAddr"))
)
if mibBuilder.loadTexts:
    ciscoDmsHaClusterNodeDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDmsHaClusterNodeDown.setDescription("This notification is generated when it is detected that a node in a managed DMS cluster has transitioned to inactive state, that is, the value of the object 'cdmsHaDmmClusterMemberOperState' or 'cdmsHaVpClusterMemberOperState' has transitioned to 'shutdown'.")

cdmsDmsHaClusterConfigChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 0, 7)
)
cdmsDmsHaClusterConfigChange.setObjects(
    ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsHaClusterHistClusterName")
)
if mibBuilder.loadTexts:
    cdmsDmsHaClusterConfigChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdmsDmsHaClusterConfigChange.setDescription("This notification is generated when it is detected that the configuration of a managed DMS cluster has been altered. Configuration changes that trigger this notification include modifications to the virtual IP address and the virtual IP address type.")


# Notifications groups

ciscoDmsNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 11)
)
ciscoDmsNotificationsGroup.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsMediaPlayerRegistered"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsMediaPlayerUp"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsMediaPlayerDown"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsMediaPlayerAddrTaken"))
)
if mibBuilder.loadTexts:
    ciscoDmsNotificationsGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoDmsNotificationsGroup.setDescription("A collection of objects that provides information about DMS notifications.")

ciscoDmsAdvancedNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 12)
)
ciscoDmsAdvancedNotificationsGroup.setObjects(
    ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "cdmsDmsHaClusterConfigChange")
)
if mibBuilder.loadTexts:
    ciscoDmsAdvancedNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDmsAdvancedNotificationsGroup.setDescription("Please enter the description here")

ciscoDmsNotificationsGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 2, 16)
)
ciscoDmsNotificationsGroupRev1.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsMediaPlayerRegistered"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsMediaPlayerUp"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsMediaPlayerDown"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsMediaPlayerAddrTaken"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsHaClusterNodeUp"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsHaClusterNodeDown"))
)
if mibBuilder.loadTexts:
    ciscoDmsNotificationsGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDmsNotificationsGroupRev1.setDescription("A collection of objects that provides information about DMS notifications. This revision adds support for High Availability (HA).")


# Agent capabilities


# Module compliance

ciscoDmsMonitorMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 1, 1)
)
ciscoDmsMonitorMIBCompliance.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsSystemGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsFeatureGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsInventoryGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsFeatureAdvancedGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsServerGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDamGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsSecurityGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsUserGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsEventGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsHaGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsHaAdvancedGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsNotificationCntlGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsNotificationsGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsAdvancedNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoDmsMonitorMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoDmsMonitorMIBCompliance.setDescription("The compliance statement for SNMP entities the Cisco Digital Media System MIB.")

ciscoDmsMonitorMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 655, 2, 1, 2)
)
ciscoDmsMonitorMIBComplianceRev1.setObjects(
      *(("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsSystemGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsFeatureGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsInventoryGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsFeatureAdvancedGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsServerGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDamGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsSecurityGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsUserGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsEventGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsNotificationCntlGroupRev1"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsNotificationsGroupRev1"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsAdvancedNotificationsGroup"),
        ("CISCO-DIGITAL-MEDIA-SYSTEMS-MIB", "ciscoDmsHaGroup"))
)
if mibBuilder.loadTexts:
    ciscoDmsMonitorMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDmsMonitorMIBComplianceRev1.setDescription("The compliance statement for SNMP entities the Cisco Digital Media System MIB. This revision adds support for High Availability (HA).")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DIGITAL-MEDIA-SYSTEMS-MIB",
    **{"CDmsUserAuthenMethod": CDmsUserAuthenMethod,
       "CDmsServerType": CDmsServerType,
       "CDmsElementType": CDmsElementType,
       "CDmsFunctionalStatus": CDmsFunctionalStatus,
       "CDmsEmailAddress": CDmsEmailAddress,
       "CDmsLicensedFeature": CDmsLicensedFeature,
       "ciscoDigitalMediaSystemsMIB": ciscoDigitalMediaSystemsMIB,
       "ciscoDmsMonitorMIBNotifs": ciscoDmsMonitorMIBNotifs,
       "ciscoDmsMediaPlayerRegistered": ciscoDmsMediaPlayerRegistered,
       "ciscoDmsMediaPlayerUp": ciscoDmsMediaPlayerUp,
       "ciscoDmsMediaPlayerDown": ciscoDmsMediaPlayerDown,
       "ciscoDmsMediaPlayerAddrTaken": ciscoDmsMediaPlayerAddrTaken,
       "ciscoDmsHaClusterNodeUp": ciscoDmsHaClusterNodeUp,
       "ciscoDmsHaClusterNodeDown": ciscoDmsHaClusterNodeDown,
       "cdmsDmsHaClusterConfigChange": cdmsDmsHaClusterConfigChange,
       "ciscoDmsMonitorMIBObjects": ciscoDmsMonitorMIBObjects,
       "cdmsSystem": cdmsSystem,
       "cdmsMajorVersion": cdmsMajorVersion,
       "cdmsMinorVersion": cdmsMinorVersion,
       "cdmsPatchVersion": cdmsPatchVersion,
       "cdmsAdministrator": cdmsAdministrator,
       "cdmsFeatures": cdmsFeatures,
       "cdmsFeatureSummary": cdmsFeatureSummary,
       "cdmsLicensableFeatures": cdmsLicensableFeatures,
       "cdmsLicensedFeatures": cdmsLicensedFeatures,
       "cdmsLastLicenseUpdate": cdmsLastLicenseUpdate,
       "cdmsLicensedFeatureTable": cdmsLicensedFeatureTable,
       "cdmsLicensedFeatureEntry": cdmsLicensedFeatureEntry,
       "cdmsLicensedFeature": cdmsLicensedFeature,
       "cdmsLicensedFeatureIndex": cdmsLicensedFeatureIndex,
       "cdmsLicensedFeatureLimit": cdmsLicensedFeatureLimit,
       "cdmsLicensedFeatureDescription": cdmsLicensedFeatureDescription,
       "cdmsLicensedFeatureInstallDate": cdmsLicensedFeatureInstallDate,
       "cdmsLicensedFeatureLimitRev1": cdmsLicensedFeatureLimitRev1,
       "cdmsInventory": cdmsInventory,
       "cdmsInventoryGlobalCounters": cdmsInventoryGlobalCounters,
       "cdmsNumMediaIngestionDevices": cdmsNumMediaIngestionDevices,
       "cdmsNumMediaPlayerDevices": cdmsNumMediaPlayerDevices,
       "cdmsNumVideoPortalDevices": cdmsNumVideoPortalDevices,
       "cdmsInventoryTable": cdmsInventoryTable,
       "cdmsInventoryEntry": cdmsInventoryEntry,
       "cdmsInventoryElementType": cdmsInventoryElementType,
       "cdmsInventoryElementId": cdmsInventoryElementId,
       "cdmsInventoryElementMacAddress": cdmsInventoryElementMacAddress,
       "cdmsInventoryElementAddrType": cdmsInventoryElementAddrType,
       "cdmsInventoryElementAddress": cdmsInventoryElementAddress,
       "cdmsInventoryElementMetadata": cdmsInventoryElementMetadata,
       "cdmsInventoryElementState": cdmsInventoryElementState,
       "cdmsServers": cdmsServers,
       "cdmsServerTable": cdmsServerTable,
       "cdmsServerEntry": cdmsServerEntry,
       "cdmsServerType": cdmsServerType,
       "cdmsServerAddrType": cdmsServerAddrType,
       "cdmsServerAddress": cdmsServerAddress,
       "cdmsServerState": cdmsServerState,
       "cdmsServerStatus": cdmsServerStatus,
       "cdmsDamServices": cdmsDamServices,
       "cdmsDamGlobalCounters": cdmsDamGlobalCounters,
       "cdmsNumContentElements": cdmsNumContentElements,
       "cdmsNumAuthenRequestsApproved": cdmsNumAuthenRequestsApproved,
       "cdmsNumAuthenRequestsDeclined": cdmsNumAuthenRequestsDeclined,
       "cdmsSecurity": cdmsSecurity,
       "cdmsSecurityGlobalCounters": cdmsSecurityGlobalCounters,
       "cdmsNumAuthenRequests": cdmsNumAuthenRequests,
       "cdmsSecurityConfiguration": cdmsSecurityConfiguration,
       "cdmsAuthenticationMode": cdmsAuthenticationMode,
       "cdmsUserGroup": cdmsUserGroup,
       "cdmsNumUsers": cdmsNumUsers,
       "cdmsNumActiveDmmUsers": cdmsNumActiveDmmUsers,
       "cdmsNumActiveVpUsers": cdmsNumActiveVpUsers,
       "cdmsLastUserLastChange": cdmsLastUserLastChange,
       "cdmsEvents": cdmsEvents,
       "cdmsEventConfiguration": cdmsEventConfiguration,
       "cdmsEventStatistics": cdmsEventStatistics,
       "cdmsNumEvents": cdmsNumEvents,
       "cdmsNumEventRate": cdmsNumEventRate,
       "cdmsNumAlarms": cdmsNumAlarms,
       "cdmsNumAlarmRate": cdmsNumAlarmRate,
       "cdmsNumNotifications": cdmsNumNotifications,
       "cdmsNumNotificationRate": cdmsNumNotificationRate,
       "cdmsHa": cdmsHa,
       "cdmsHaClusterInfo": cdmsHaClusterInfo,
       "cdmsHaClusterEnabled": cdmsHaClusterEnabled,
       "cdmsHaClusterName": cdmsHaClusterName,
       "cdmsHaClusterComposition": cdmsHaClusterComposition,
       "cdmsHaDmmCluster": cdmsHaDmmCluster,
       "cdmsHaClusterNumTotalDmms": cdmsHaClusterNumTotalDmms,
       "cdmsHaClusterNumActiveDmms": cdmsHaClusterNumActiveDmms,
       "cdmsHaClusterDmmVipType": cdmsHaClusterDmmVipType,
       "cdmsHaClusterDmmVip": cdmsHaClusterDmmVip,
       "cdmsHaDmmClusterMemberTable": cdmsHaDmmClusterMemberTable,
       "cdmsHaDmmClusterMemberEntry": cdmsHaDmmClusterMemberEntry,
       "cdmsHaDmmClusterMemberAddrType": cdmsHaDmmClusterMemberAddrType,
       "cdmsHaDmmClusterMemberAddress": cdmsHaDmmClusterMemberAddress,
       "cdmsHaDmmClusterMemberIsPrimary": cdmsHaDmmClusterMemberIsPrimary,
       "cdmsHaDmmClusterMemberOperState": cdmsHaDmmClusterMemberOperState,
       "cdmsHaVpCluster": cdmsHaVpCluster,
       "cdmsHaVpClusterNumClusters": cdmsHaVpClusterNumClusters,
       "cdmsHaVpClusterMemberTable": cdmsHaVpClusterMemberTable,
       "cdmsHaVpClusterMemberEntry": cdmsHaVpClusterMemberEntry,
       "cdmsHaVpClusterMemberClusterName": cdmsHaVpClusterMemberClusterName,
       "cdmsHaVpClusterMemberVipType": cdmsHaVpClusterMemberVipType,
       "cdmsHaVpClusterMemberVip": cdmsHaVpClusterMemberVip,
       "cdmsHaVpClusterMemberAddrType": cdmsHaVpClusterMemberAddrType,
       "cdmsHaVpClusterMemberAddress": cdmsHaVpClusterMemberAddress,
       "cdmsHaVpClusterMemberIsPrimary": cdmsHaVpClusterMemberIsPrimary,
       "cdmsHaVpClusterMemberOperState": cdmsHaVpClusterMemberOperState,
       "cdmsHaClusterStatus": cdmsHaClusterStatus,
       "cdmsHaClusterLastDmmStatusChangeTime": cdmsHaClusterLastDmmStatusChangeTime,
       "cdmsHaClusterLastDmmStatusChangeAddrType": cdmsHaClusterLastDmmStatusChangeAddrType,
       "cdmsHaClusterLastDmmStatusChangeAddress": cdmsHaClusterLastDmmStatusChangeAddress,
       "cdmsHaClusterLastVpStatusChangeTime": cdmsHaClusterLastVpStatusChangeTime,
       "cdmsHaClusterLastVpStatusChangeCluster": cdmsHaClusterLastVpStatusChangeCluster,
       "cdmsHaClusterLastStatusChangeVpAddrType": cdmsHaClusterLastStatusChangeVpAddrType,
       "cdmsHaClusterLastVpStatusChangeVpAddress": cdmsHaClusterLastVpStatusChangeVpAddress,
       "cdmsHaClusterStatusHistory": cdmsHaClusterStatusHistory,
       "cdmsHaClusterHistoryMaxRecords": cdmsHaClusterHistoryMaxRecords,
       "cdmsHaClusterHistoryTable": cdmsHaClusterHistoryTable,
       "cdmsHaClusterHistoryEntry": cdmsHaClusterHistoryEntry,
       "cdmsHaClusterHistId": cdmsHaClusterHistId,
       "cdmsHaClusterHistTimestamp": cdmsHaClusterHistTimestamp,
       "cdmsHaClusterHistClusterName": cdmsHaClusterHistClusterName,
       "cdmsHaClusterHistNodeType": cdmsHaClusterHistNodeType,
       "cdmsHaClusterHistNodeNewStatus": cdmsHaClusterHistNodeNewStatus,
       "cdmsHaClusterHistNodeAddrType": cdmsHaClusterHistNodeAddrType,
       "cdmsHaClusterHistNodeAddr": cdmsHaClusterHistNodeAddr,
       "cdmsNotifControl": cdmsNotifControl,
       "cdmsMediaPlayerRegisteredEnable": cdmsMediaPlayerRegisteredEnable,
       "cdmsMediaPlayerUpEnable": cdmsMediaPlayerUpEnable,
       "cdmsMediaPlayerDownEnable": cdmsMediaPlayerDownEnable,
       "cdmsMediaPlayerAddrTakenEnable": cdmsMediaPlayerAddrTakenEnable,
       "cdmsHaClusterNodeUpEnable": cdmsHaClusterNodeUpEnable,
       "cdmsHaClusterNodeDownEnable": cdmsHaClusterNodeDownEnable,
       "cdmsHaClusterConfigChangeEnable": cdmsHaClusterConfigChangeEnable,
       "ciscoDmsMonitorMIBConform": ciscoDmsMonitorMIBConform,
       "ciscoDmsMonitorMIBCompliances": ciscoDmsMonitorMIBCompliances,
       "ciscoDmsMonitorMIBCompliance": ciscoDmsMonitorMIBCompliance,
       "ciscoDmsMonitorMIBComplianceRev1": ciscoDmsMonitorMIBComplianceRev1,
       "ciscoDmsMonitorMIBGroups": ciscoDmsMonitorMIBGroups,
       "ciscoDmsSystemGroup": ciscoDmsSystemGroup,
       "ciscoDmsFeatureGroup": ciscoDmsFeatureGroup,
       "ciscoDmsFeatureAdvancedGroup": ciscoDmsFeatureAdvancedGroup,
       "ciscoDmsInventoryGroup": ciscoDmsInventoryGroup,
       "ciscoDmsServerGroup": ciscoDmsServerGroup,
       "ciscoDamGroup": ciscoDamGroup,
       "ciscoDmsSecurityGroup": ciscoDmsSecurityGroup,
       "ciscoDmsUserGroup": ciscoDmsUserGroup,
       "ciscoDmsEventGroup": ciscoDmsEventGroup,
       "ciscoDmsNotificationCntlGroup": ciscoDmsNotificationCntlGroup,
       "ciscoDmsNotificationsGroup": ciscoDmsNotificationsGroup,
       "ciscoDmsAdvancedNotificationsGroup": ciscoDmsAdvancedNotificationsGroup,
       "ciscoDmsHaGroup": ciscoDmsHaGroup,
       "ciscoDmsHaAdvancedGroup": ciscoDmsHaAdvancedGroup,
       "ciscoDmsNotificationCntlGroupRev1": ciscoDmsNotificationCntlGroupRev1,
       "ciscoDmsNotificationsGroupRev1": ciscoDmsNotificationsGroupRev1}
)
