# SNMP MIB module (CISCO-CALLHOME-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CALLHOME-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:28 2026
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

(SyslogSeverity,) = mibBuilder.importSymbols(
    "CISCO-SYSLOG-MIB",
    "SyslogSeverity")

(CiscoURLString,
 CiscoVrfName,
 EntPhysicalIndexOrZero) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoURLString",
    "CiscoVrfName",
    "EntPhysicalIndexOrZero")

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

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

(sysName,) = mibBuilder.importSymbols(
    "SNMPv2-MIB",
    "sysName")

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
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoCallHomeMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300)
)
if mibBuilder.loadTexts:
    ciscoCallHomeMIB.setRevisions(
        ("2015-11-20 00:00",
         "2012-04-27 00:00",
         "2010-11-08 00:00",
         "2009-05-04 00:00",
         "2009-04-09 00:00",
         "2008-07-01 00:00",
         "2007-12-19 00:00",
         "2007-03-29 00:00",
         "2006-03-30 00:00",
         "2004-08-02 00:00",
         "2004-02-11 00:00",
         "2004-02-09 00:00",
         "2003-10-30 00:00",
         "2003-05-20 00:00",
         "2002-10-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCallHomeMIB.setLastUpdated("201511200000Z")
if mibBuilder.loadTexts:
    ciscoCallHomeMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoCallHomeMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoCallHomeMIB.setDescription("The MIB module for the management of Call Home feature within the framework of Cisco's Call Home architecture. Customers deploying solutions to run mission critical applications such as storage solutions demand very high availability and Serviceability from their products and/or support partners. To meet these requirements, a feature called 'Call Home' is provided which allows the system experiencing Hardware/Software problems to automatically send the relevant failure information back to the Support Center at the Support Partners for troubleshooting or to get replacement hardware dispatched. This feature also provides advanced features that allow storage systems to send performance, accounting and system health information in addition to just the fault information.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CallHomeAlert(TextualConvention, Integer32):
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
        *(("noOp", 1),
          ("test", 2),
          ("inventory", 3))
    )

    if mibBuilder.loadTexts:
        description = "The type of the Call Home alert. noOp (1) - no alert test (2) - alert name 'Test' inventory (3) - alert name 'Inventory' ."


class CallHomeMsgFormat(TextualConvention, Integer32):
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
        *(("xml", 1),
          ("fullText", 2),
          ("shortText", 3))
    )

    if mibBuilder.loadTexts:
        description = "Call Home Message format. xml (1) - XML (Extensible Markup Language) - encoded. fullText (2) - Plain text without any encoding. shortText (3) - Short text without any encoding The context of the Call Home message depends on the message. In general, all the Call Home message is sent with following information : 'Subject : System Notification from ' 'TimeStamp :' 'Message Name :' 'Message Type :' 'Level :' 'Message Device ID :' 'Customer ID :' (optional) 'Contract ID :' (optional) 'Site ID :' (optional) 'Server ID :' 'Message Description :' 'Device Name :' 'Contact Name :' 'Contact email :' 'Contact Phone :' (optional) 'Street Address :' (optional) 'Model Name :' 'Serial Number :' 'Part Number :' 'Chassis Hardware Version :' 'Supervisor Software Version :' Following information are required only if a hardware event caused the Call Home message : 'Affected FRU' 'Affected FRU Serial Number' 'Affected FRU Slot :' 'Affected FRU Hardware Version :' 'Affected FRU Software Version :' Following is required for all the messages : 'Command Output :' The command output may depend on the implementation and severity of the Call Home message. But at minimum, following information which are contained in the output of the CLI commands must be included. - Hardware model - software version - context information explaining the state of the device. - uptime - brief inventory information The exact format depends on the format type chosen. For 'xml', the above information is encoded in the XML format. For 'fullText', above information is sent out in plain text. For 'shortText', only following information is provided in plain text: 'Subject : System Notification from ' 'Device Id : ' 'TimeStamp : ' 'Error Message : ' 'Severity Level :' ."
    if mibBuilder.loadTexts:
        reference = "For more information on the XML, refer to RFC3023."


class CallHomeTransportMethod(TextualConvention, Integer32):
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
        *(("email", 1),
          ("ftp", 2),
          ("http", 3),
          ("emailAndHttp", 4))
    )

    if mibBuilder.loadTexts:
        description = "Call Home transport mechanism used to deliver the alert messages. email (1), - via email ftp (2), - via ftp http (3), - via http emailAndHttp (4) - via both email and http ."


class CallHomeMsgLevel(TextualConvention, Integer32):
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("debug", 1),
          ("normal", 2),
          ("notification", 3),
          ("warning", 4),
          ("minor", 5),
          ("major", 6),
          ("critical", 7),
          ("fatal", 8),
          ("disaster", 9),
          ("catastrophic", 10))
    )

    if mibBuilder.loadTexts:
        description = "This object contains the severity level for use as a threshold for filtering the alerts sent to a destination profile. It ranges from 1 to 10, with 10 being highest severity."


class AlertGroupList(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 8),
    )

    if mibBuilder.loadTexts:
        description = "AlertGroups are a pre-defined set of Call Home alerts. Users can specify these alert groups for a destination profile, to choose the Call Home alerts messages to be sent out to the destination. This object represents the list of alert groups (alert group types) configured for a destination profile. Each 'bit' within the value of an object of this type, specifies a configured alert group type. Bit position '0' ( most significant bit) in the value of this object is reserved. The value of each 'bit' (set/reset) represents whether an alert group type is configured or not for a particular destination profile. Bit position 1, represents whether the 'callHomeAlertGroupName' corresponding to the 'callHomeAlertGroupTypeIndex' 1 in the 'callHomeAlertGroupTypeTable' is configured or not for a particular destination profile. Bit position 2, represents whether the 'callHomeAlertGroupName' corresponding to the 'callHomeAlertGroupTypeIndex' 2 in the 'callHomeAlertGroupTypeTable' is configured or not for a particular destination profile. If there is no entry in the 'alertGroupTypeTable', with 'alertGroupTypeIndex' 'n', then bit position 'n' in the value of this object is irrelevant. If the length of an object of this type is less than 8 bytes, then the alert group types which are not represented are not considered to be part of this list, i.e., effectively, the string is extended to be of length 8 bytes by appending bytes containing x'00'. Note that this means that the zero length string represents the 'list is empty' value."


class CallHomeDataPrivacyLevel(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("normal", 0),
          ("high", 1),
          ("hostnameAndNormal", 2),
          ("hostnameAndHigh", 3))
    )

    if mibBuilder.loadTexts:
        description = "Call Home data privacy which scrubs data from running configuration file to protect the privacy of the user. normal (0) - scrubs all normal privacy level commands high (1) - scrubs all high privacy level commands which includes normal privacy level commands and the IP domain name and IP address commands hostnameAndNormal (2) - scrubs all normal privacy level commands plus hostname command hostnameAndHigh (3) - scrubs all high privacy level commands plus hostname command"


# MIB Managed Objects in the order of their OIDs

_CcmCallHomeNotifications_ObjectIdentity = ObjectIdentity
ccmCallHomeNotifications = _CcmCallHomeNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 0)
)
_CiscoCallHomeMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCallHomeMIBObjects = _CiscoCallHomeMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1)
)
_CcmCallHomeConfiguration_ObjectIdentity = ObjectIdentity
ccmCallHomeConfiguration = _CcmCallHomeConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1)
)
_CallHomeEnable_Type = TruthValue
_CallHomeEnable_Object = MibScalar
callHomeEnable = _CallHomeEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 1),
    _CallHomeEnable_Type()
)
callHomeEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeEnable.setStatus("current")
if mibBuilder.loadTexts:
    callHomeEnable.setDescription("This object enables/disables the Call Home infrastructure on the local device.")


class _SysContactPhoneNumber_Type(SnmpAdminString):
    """Custom type sysContactPhoneNumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(12, 12),
        ValueSizeConstraint(13, 17),
    )


_SysContactPhoneNumber_Type.__name__ = "SnmpAdminString"
_SysContactPhoneNumber_Object = MibScalar
sysContactPhoneNumber = _SysContactPhoneNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 2),
    _SysContactPhoneNumber_Type()
)
sysContactPhoneNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sysContactPhoneNumber.setStatus("current")
if mibBuilder.loadTexts:
    sysContactPhoneNumber.setDescription("The phone number of the contact person for this managed node. The phone number must start with '+' and contains only numeric characters except for space and '-'. Some valid phone numbers are +44 20 8332 9091 +45 44886556 +81-46-215-4678 +1-650-327-2600 A set operation on this object with a invalid format will result in an error.")
_SysContactEmailAddress_Type = SnmpAdminString
_SysContactEmailAddress_Object = MibScalar
sysContactEmailAddress = _SysContactEmailAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 3),
    _SysContactEmailAddress_Type()
)
sysContactEmailAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sysContactEmailAddress.setStatus("current")
if mibBuilder.loadTexts:
    sysContactEmailAddress.setDescription("The email address of the contact person for this managed node. The format of this object is an e-mail address which conforms to RFC822 and RFC1123 'addr-spec' syntax. Some valid Email Addresses are raj@helpme.com, bob@service.com, mtom@abc.caview.ca.us A set operation on this object with a invalid format will result in an error.")
_SysStreetAddress_Type = SnmpAdminString
_SysStreetAddress_Object = MibScalar
sysStreetAddress = _SysStreetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 4),
    _SysStreetAddress_Type()
)
sysStreetAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    sysStreetAddress.setStatus("current")
if mibBuilder.loadTexts:
    sysStreetAddress.setDescription("The mailing address of this managed node.")
_CallHomeCustomerId_Type = SnmpAdminString
_CallHomeCustomerId_Object = MibScalar
callHomeCustomerId = _CallHomeCustomerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 5),
    _CallHomeCustomerId_Type()
)
callHomeCustomerId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeCustomerId.setStatus("current")
if mibBuilder.loadTexts:
    callHomeCustomerId.setDescription("A string, in whatever format is appropriate, to identify the customer.")
_CallHomeContractId_Type = SnmpAdminString
_CallHomeContractId_Object = MibScalar
callHomeContractId = _CallHomeContractId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 6),
    _CallHomeContractId_Type()
)
callHomeContractId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeContractId.setStatus("current")
if mibBuilder.loadTexts:
    callHomeContractId.setDescription("A string, in whatever format is appropriate, to identify the support contract between the customer and support partner.")
_CallHomeSiteId_Type = SnmpAdminString
_CallHomeSiteId_Object = MibScalar
callHomeSiteId = _CallHomeSiteId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 7),
    _CallHomeSiteId_Type()
)
callHomeSiteId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeSiteId.setStatus("current")
if mibBuilder.loadTexts:
    callHomeSiteId.setDescription("A location identifier of this device.")


class _CallHomeDeviceServicePriority_Type(SyslogSeverity):
    """Custom type callHomeDeviceServicePriority based on SyslogSeverity"""
    defaultValue = 8


_CallHomeDeviceServicePriority_Type.__name__ = "SyslogSeverity"
_CallHomeDeviceServicePriority_Object = MibScalar
callHomeDeviceServicePriority = _CallHomeDeviceServicePriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 8),
    _CallHomeDeviceServicePriority_Type()
)
callHomeDeviceServicePriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeDeviceServicePriority.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDeviceServicePriority.setDescription("The service priority of the device. This determines how fast the device has to be serviced.")
_CallHomeAlertAction_Type = CallHomeAlert
_CallHomeAlertAction_Object = MibScalar
callHomeAlertAction = _CallHomeAlertAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 9),
    _CallHomeAlertAction_Type()
)
callHomeAlertAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeAlertAction.setStatus("current")
if mibBuilder.loadTexts:
    callHomeAlertAction.setDescription("This object acts as a trigger by which the generation of a particular type of alert can be verified. Specifically, setting this object to a type of alert triggers the sending of a Call Home message for the specified type so that the Call Home backend is activated. No action is taken if this object is set to 'noOp'. The value of the object when read is always 'noOp'.")


class _CallHomeAlertActionStatus_Type(Integer32):
    """Custom type callHomeAlertActionStatus based on Integer32"""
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
        *(("unknown", 1),
          ("successful", 2),
          ("inprogress", 3),
          ("failed", 4))
    )


_CallHomeAlertActionStatus_Type.__name__ = "Integer32"
_CallHomeAlertActionStatus_Object = MibScalar
callHomeAlertActionStatus = _CallHomeAlertActionStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 10),
    _CallHomeAlertActionStatus_Type()
)
callHomeAlertActionStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    callHomeAlertActionStatus.setStatus("current")
if mibBuilder.loadTexts:
    callHomeAlertActionStatus.setDescription("This object provides the status of the last Call Home action invocation. unknown (1) - unknown successful (2) - successful inprogress (3) - action in progress failed (4) - failed If the value of this object is 'failed', then the callHomeAlertActionFailureCause provides the cause for the failure. Management stations could read value of this object after a successful set to the callHomeAlertAction object to find out the result of the test.")
_CallHomeAlertActionFailureCause_Type = SnmpAdminString
_CallHomeAlertActionFailureCause_Object = MibScalar
callHomeAlertActionFailureCause = _CallHomeAlertActionFailureCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 11),
    _CallHomeAlertActionFailureCause_Type()
)
callHomeAlertActionFailureCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    callHomeAlertActionFailureCause.setStatus("current")
if mibBuilder.loadTexts:
    callHomeAlertActionFailureCause.setDescription("This object provides the failure cause for the last Call Home test invocation. Note that this object is valid only if value of callHomeAlertActionStatus is 'failed'.")
_CallHomeDestProfileTable_Object = MibTable
callHomeDestProfileTable = _CallHomeDestProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 12)
)
if mibBuilder.loadTexts:
    callHomeDestProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestProfileTable.setDescription("This table contains destination profiles. The Call Home feature requires the destination profiles to be setup to be able to send the Call Home messages to destinations configured.")
_CallHomeDestProfileEntry_Object = MibTableRow
callHomeDestProfileEntry = _CallHomeDestProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 12, 1)
)
callHomeDestProfileEntry.setIndexNames(
    (0, "CISCO-CALLHOME-MIB", "callHomeDestProfileName"),
)
if mibBuilder.loadTexts:
    callHomeDestProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestProfileEntry.setDescription("An entry containing information about a Call Home destination.")


class _CallHomeDestProfileName_Type(SnmpAdminString):
    """Custom type callHomeDestProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 31),
    )


_CallHomeDestProfileName_Type.__name__ = "SnmpAdminString"
_CallHomeDestProfileName_Object = MibTableColumn
callHomeDestProfileName = _CallHomeDestProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 12, 1, 1),
    _CallHomeDestProfileName_Type()
)
callHomeDestProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    callHomeDestProfileName.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestProfileName.setDescription("Name of the destination profile.")


class _CallHomeDestProfileMsgFormat_Type(CallHomeMsgFormat):
    """Custom type callHomeDestProfileMsgFormat based on CallHomeMsgFormat"""
    defaultValue = 1


_CallHomeDestProfileMsgFormat_Type.__name__ = "CallHomeMsgFormat"
_CallHomeDestProfileMsgFormat_Object = MibTableColumn
callHomeDestProfileMsgFormat = _CallHomeDestProfileMsgFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 12, 1, 2),
    _CallHomeDestProfileMsgFormat_Type()
)
callHomeDestProfileMsgFormat.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    callHomeDestProfileMsgFormat.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestProfileMsgFormat.setDescription("The Call Home format used with profile while sending the message.")


class _CallHomeDestProfileMaxMsgSize_Type(Unsigned32):
    """Custom type callHomeDestProfileMaxMsgSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000000),
    )


_CallHomeDestProfileMaxMsgSize_Type.__name__ = "Unsigned32"
_CallHomeDestProfileMaxMsgSize_Object = MibTableColumn
callHomeDestProfileMaxMsgSize = _CallHomeDestProfileMaxMsgSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 12, 1, 3),
    _CallHomeDestProfileMaxMsgSize_Type()
)
callHomeDestProfileMaxMsgSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    callHomeDestProfileMaxMsgSize.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestProfileMaxMsgSize.setUnits("bytes")
if mibBuilder.loadTexts:
    callHomeDestProfileMaxMsgSize.setDescription("Maximum message size that can be sent to destination pointed to by this destination profile. Implementations are allowed to assign default value. A value of 0 for this object indicates no limitation on maximum message size that can be sent to destination pointed to by this destination profile. If the maximum message size is greater than the maximum value reportable by this object then this object should report its maximum value (1,000,000) and callHomeDestProfileHiMaxMsgSize must be used to report the maximum message size.")


class _CallHomeDestProfileTrnsprtMthd_Type(CallHomeTransportMethod):
    """Custom type callHomeDestProfileTrnsprtMthd based on CallHomeTransportMethod"""
    defaultValue = 1


_CallHomeDestProfileTrnsprtMthd_Type.__name__ = "CallHomeTransportMethod"
_CallHomeDestProfileTrnsprtMthd_Object = MibTableColumn
callHomeDestProfileTrnsprtMthd = _CallHomeDestProfileTrnsprtMthd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 12, 1, 4),
    _CallHomeDestProfileTrnsprtMthd_Type()
)
callHomeDestProfileTrnsprtMthd.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    callHomeDestProfileTrnsprtMthd.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestProfileTrnsprtMthd.setDescription("Call Home transport method used to deliver the alert messages.")
_CallHomeDestProfileStatus_Type = RowStatus
_CallHomeDestProfileStatus_Object = MibTableColumn
callHomeDestProfileStatus = _CallHomeDestProfileStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 12, 1, 5),
    _CallHomeDestProfileStatus_Type()
)
callHomeDestProfileStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    callHomeDestProfileStatus.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestProfileStatus.setDescription("Status of this row.")


class _CallHomeDestProfileMsgLevel_Type(CallHomeMsgLevel):
    """Custom type callHomeDestProfileMsgLevel based on CallHomeMsgLevel"""
    defaultValue = 1


_CallHomeDestProfileMsgLevel_Type.__name__ = "CallHomeMsgLevel"
_CallHomeDestProfileMsgLevel_Object = MibTableColumn
callHomeDestProfileMsgLevel = _CallHomeDestProfileMsgLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 12, 1, 6),
    _CallHomeDestProfileMsgLevel_Type()
)
callHomeDestProfileMsgLevel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    callHomeDestProfileMsgLevel.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestProfileMsgLevel.setDescription("This object contains the threshold level, used for filtering alert messages sent to a destination. Call Home alert message with severity level lower than the configured threshold level would not be sent. The default threshold level is debug (1), which means all the alert messages will be sent.")
_CallHomeDestProfileAlertGroups_Type = AlertGroupList
_CallHomeDestProfileAlertGroups_Object = MibTableColumn
callHomeDestProfileAlertGroups = _CallHomeDestProfileAlertGroups_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 12, 1, 7),
    _CallHomeDestProfileAlertGroups_Type()
)
callHomeDestProfileAlertGroups.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    callHomeDestProfileAlertGroups.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestProfileAlertGroups.setDescription("This object represent the list of configured alert groups for this destination profile. User can modify the configured alert groups, by Setting/Resetting the appropriate bits in this object. Setting a bit to '1' means that the alert group is configured and alerts for this alert group would be sent to the destination profile. Resetting a bit to '0', means that alert group is not configured and alerts for this alert group would not be sent to the destination profile.")


class _CallHomeDestProfileActive_Type(TruthValue):
    """Custom type callHomeDestProfileActive based on TruthValue"""
    defaultValue = 1


_CallHomeDestProfileActive_Type.__name__ = "TruthValue"
_CallHomeDestProfileActive_Object = MibTableColumn
callHomeDestProfileActive = _CallHomeDestProfileActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 12, 1, 8),
    _CallHomeDestProfileActive_Type()
)
callHomeDestProfileActive.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    callHomeDestProfileActive.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestProfileActive.setDescription("The object specifies whether the profile is active. A value of 'true' indicates that the profile is active. A value of 'false' indicates that the profile is not active.")
_CallHomeDestProfileHiMaxMsgSize_Type = Unsigned32
_CallHomeDestProfileHiMaxMsgSize_Object = MibTableColumn
callHomeDestProfileHiMaxMsgSize = _CallHomeDestProfileHiMaxMsgSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 12, 1, 9),
    _CallHomeDestProfileHiMaxMsgSize_Type()
)
callHomeDestProfileHiMaxMsgSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    callHomeDestProfileHiMaxMsgSize.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestProfileHiMaxMsgSize.setUnits("bytes")
if mibBuilder.loadTexts:
    callHomeDestProfileHiMaxMsgSize.setDescription("Maximum size of the message that can be sent to destination pointed to by this destination profile. A value of zero for this object indicates that there is no limitation on maximum size of message that can be sent to destination pointed to by this destination profile.")


class _CallHomeEmailAddrTblMaxEntries_Type(Unsigned32):
    """Custom type callHomeEmailAddrTblMaxEntries based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CallHomeEmailAddrTblMaxEntries_Type.__name__ = "Unsigned32"
_CallHomeEmailAddrTblMaxEntries_Object = MibScalar
callHomeEmailAddrTblMaxEntries = _CallHomeEmailAddrTblMaxEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 13),
    _CallHomeEmailAddrTblMaxEntries_Type()
)
callHomeEmailAddrTblMaxEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    callHomeEmailAddrTblMaxEntries.setStatus("current")
if mibBuilder.loadTexts:
    callHomeEmailAddrTblMaxEntries.setDescription("The maximum number of entries that the agent supports in the callHomeDestEmailAddressTable. A value of zero indicates no limitation on the number of entries in callHomeDestEmailAddressTable.")
_CallHomeDestEmailAddressTable_Object = MibTable
callHomeDestEmailAddressTable = _CallHomeDestEmailAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 14)
)
if mibBuilder.loadTexts:
    callHomeDestEmailAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestEmailAddressTable.setDescription("This table contains email addresses and HTTP URLs for the destination profiles.")
_CallHomeDestEmailAddressEntry_Object = MibTableRow
callHomeDestEmailAddressEntry = _CallHomeDestEmailAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 14, 1)
)
callHomeDestEmailAddressEntry.setIndexNames(
    (0, "CISCO-CALLHOME-MIB", "callHomeDestProfileName"),
    (0, "CISCO-CALLHOME-MIB", "callHomeDestEmailAddressIndex"),
)
if mibBuilder.loadTexts:
    callHomeDestEmailAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestEmailAddressEntry.setDescription("An entry containing information about a Call Home destination email address or a destination HTTP URL.")


class _CallHomeDestEmailAddressIndex_Type(Unsigned32):
    """Custom type callHomeDestEmailAddressIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CallHomeDestEmailAddressIndex_Type.__name__ = "Unsigned32"
_CallHomeDestEmailAddressIndex_Object = MibTableColumn
callHomeDestEmailAddressIndex = _CallHomeDestEmailAddressIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 14, 1, 1),
    _CallHomeDestEmailAddressIndex_Type()
)
callHomeDestEmailAddressIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    callHomeDestEmailAddressIndex.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestEmailAddressIndex.setDescription("An arbitrary integer value, greater than zero, and less than and equal to callHomeEmailAddrTblMaxEntries, which identifies an Email address. The object can be any value in the supported range if the value of callHomeEmailAddrTblMaxEntries is zero. These integer values should be non-volatile.")
_CallHomeDestEmailAddress_Type = SnmpAdminString
_CallHomeDestEmailAddress_Object = MibTableColumn
callHomeDestEmailAddress = _CallHomeDestEmailAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 14, 1, 2),
    _CallHomeDestEmailAddress_Type()
)
callHomeDestEmailAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    callHomeDestEmailAddress.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestEmailAddress.setDescription("The email address associated this destination profile. The format of this object is an e-mail address which conforms to RFC822 and RFC1123 'addr-spec' syntax. Some examples are raj@helpme.com, bob@service.com, mtom@abc.caview.ca.us. A set operation on this object with a invalid format will result in an error. This object may not be modified while the value of the corresponding instance of callHomeDestEmailAddressStatus is 'active'.")
_CallHomeDestEmailAddressStatus_Type = RowStatus
_CallHomeDestEmailAddressStatus_Object = MibTableColumn
callHomeDestEmailAddressStatus = _CallHomeDestEmailAddressStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 14, 1, 3),
    _CallHomeDestEmailAddressStatus_Type()
)
callHomeDestEmailAddressStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    callHomeDestEmailAddressStatus.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestEmailAddressStatus.setDescription("Status of this row.")


class _CallHomeDestType_Type(Integer32):
    """Custom type callHomeDestType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("email", 1),
          ("http", 2))
    )


_CallHomeDestType_Type.__name__ = "Integer32"
_CallHomeDestType_Object = MibTableColumn
callHomeDestType = _CallHomeDestType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 14, 1, 4),
    _CallHomeDestType_Type()
)
callHomeDestType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    callHomeDestType.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestType.setDescription("The type of this destination address. email - This destination address is an email address. Object callHomeDestHttpUrl is irrelevant and can not be set. http - This destination address is an HTTP URL address. Object callHomeDestEmailAddress is irrelevant and can not be set. This object may not be modified while the value of the corresponding instance of callHomeDestEmailAddressStatus is 'active'.")
_CallHomeDestHttpUrl_Type = CiscoURLString
_CallHomeDestHttpUrl_Object = MibTableColumn
callHomeDestHttpUrl = _CallHomeDestHttpUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 14, 1, 5),
    _CallHomeDestHttpUrl_Type()
)
callHomeDestHttpUrl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    callHomeDestHttpUrl.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDestHttpUrl.setDescription("The HTTP URL associated with this destination profile. This object may not be modified while the value of the corresponding instance of callHomeDestEmailAddressStatus is 'active'.")
_CallHomeEmailFrom_Type = SnmpAdminString
_CallHomeEmailFrom_Object = MibScalar
callHomeEmailFrom = _CallHomeEmailFrom_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 15),
    _CallHomeEmailFrom_Type()
)
callHomeEmailFrom.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeEmailFrom.setStatus("current")
if mibBuilder.loadTexts:
    callHomeEmailFrom.setReference("RFC 2821 - Simple Mail Transfer Protocol and RFC822 - Standard for the Format of Arpa Internet Text Messages.")
if mibBuilder.loadTexts:
    callHomeEmailFrom.setDescription("The email address that is to be used in the 'From' field when sending the email using SMTP. The format of this object is an e-mail address which conforms to RFC822 and RFC1123 'addr-spec' syntax. Some examples are raj@helpme.com, bob@service.com, mtom@abc.caview.ca.us. A set operation on this object with a invalid format will result in an error.")
_CallHomeEmailReplyTo_Type = SnmpAdminString
_CallHomeEmailReplyTo_Object = MibScalar
callHomeEmailReplyTo = _CallHomeEmailReplyTo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 16),
    _CallHomeEmailReplyTo_Type()
)
callHomeEmailReplyTo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeEmailReplyTo.setStatus("current")
if mibBuilder.loadTexts:
    callHomeEmailReplyTo.setReference("RFC 2821 - Simple Mail Transfer Protocol and RFC822 - Standard for the Format of Arpa Internet Text Messages.")
if mibBuilder.loadTexts:
    callHomeEmailReplyTo.setDescription("The email address that is to be used in the 'Reply-To' field when sending the email using SMTP. The format of this object is an e-mail address which conforms to RFC822 and RFC1123 'addr-spec' syntax. Some examples are raj@helpme.com, bob@service.com, mtom@abc.caview.ca.us. A set operation on this object with a invalid format will result in an error.")
_CallHomeEmailMsgDispNotification_Type = SnmpAdminString
_CallHomeEmailMsgDispNotification_Object = MibScalar
callHomeEmailMsgDispNotification = _CallHomeEmailMsgDispNotification_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 17),
    _CallHomeEmailMsgDispNotification_Type()
)
callHomeEmailMsgDispNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeEmailMsgDispNotification.setStatus("current")
if mibBuilder.loadTexts:
    callHomeEmailMsgDispNotification.setReference("RFC 2298 - An Extensible Message Format for Message Disposition Notifications.")
if mibBuilder.loadTexts:
    callHomeEmailMsgDispNotification.setDescription("The email address to which the Message Disposition Notification (also called 'Return Receipt') sent when the email sent from this device is read by the receiver. The format of this object is an e-mail address which conforms to RFC822 and RFC1123 'addr-spec' syntax. Some examples are raj@helpme.com, bob@service.com, mtom@abc.caview.ca.us. A set operation on this object with a invalid format will result in an error.")
_CallHomeSmtpServerAddrType_Type = InetAddressType
_CallHomeSmtpServerAddrType_Object = MibScalar
callHomeSmtpServerAddrType = _CallHomeSmtpServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 18),
    _CallHomeSmtpServerAddrType_Type()
)
callHomeSmtpServerAddrType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeSmtpServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    callHomeSmtpServerAddrType.setDescription("Address Type of the SMTP server.")
_CallHomeSmtpServerAddr_Type = InetAddress
_CallHomeSmtpServerAddr_Object = MibScalar
callHomeSmtpServerAddr = _CallHomeSmtpServerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 19),
    _CallHomeSmtpServerAddr_Type()
)
callHomeSmtpServerAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeSmtpServerAddr.setStatus("current")
if mibBuilder.loadTexts:
    callHomeSmtpServerAddr.setReference("RFC 2821 - Simple Mail Transfer Protocol.")
if mibBuilder.loadTexts:
    callHomeSmtpServerAddr.setDescription("Address of the SMTP server.")


class _CallHomeSmtpServerPort_Type(Unsigned32):
    """Custom type callHomeSmtpServerPort based on Unsigned32"""
    defaultValue = 25

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CallHomeSmtpServerPort_Type.__name__ = "Unsigned32"
_CallHomeSmtpServerPort_Object = MibScalar
callHomeSmtpServerPort = _CallHomeSmtpServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 20),
    _CallHomeSmtpServerPort_Type()
)
callHomeSmtpServerPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeSmtpServerPort.setStatus("current")
if mibBuilder.loadTexts:
    callHomeSmtpServerPort.setReference("RFC 2821 - Simple Mail Transfer Protocol.")
if mibBuilder.loadTexts:
    callHomeSmtpServerPort.setDescription("Port of the SMTP server.")


class _CcmSmtpServersTblMaxEntries_Type(Unsigned32):
    """Custom type ccmSmtpServersTblMaxEntries based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CcmSmtpServersTblMaxEntries_Type.__name__ = "Unsigned32"
_CcmSmtpServersTblMaxEntries_Object = MibScalar
ccmSmtpServersTblMaxEntries = _CcmSmtpServersTblMaxEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 21),
    _CcmSmtpServersTblMaxEntries_Type()
)
ccmSmtpServersTblMaxEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSmtpServersTblMaxEntries.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServersTblMaxEntries.setDescription("Indicates the maximum number of SMTP servers supported by this device. A value of zero indicates no limitation on the number of SMTP servers.")
_CcmSmtpServersTable_Object = MibTable
ccmSmtpServersTable = _CcmSmtpServersTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 22)
)
if mibBuilder.loadTexts:
    ccmSmtpServersTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServersTable.setDescription("This table contains a list of SMTP servers that may be used to send out Call Home e-mail messages. An entry is created and deleted by using ccmSmtpServersStatus. The maximum number of entries that can be created in this table is limited by the object ccmSmtpServersTblMaxEntries.")
_CcmSmtpServersEntry_Object = MibTableRow
ccmSmtpServersEntry = _CcmSmtpServersEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 22, 1)
)
ccmSmtpServersEntry.setIndexNames(
    (0, "CISCO-CALLHOME-MIB", "ccmSmtpServersAddrType"),
    (0, "CISCO-CALLHOME-MIB", "ccmSmtpServersAddr"),
)
if mibBuilder.loadTexts:
    ccmSmtpServersEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServersEntry.setDescription("An entry containing information about an SMTP server.")
_CcmSmtpServersAddrType_Type = InetAddressType
_CcmSmtpServersAddrType_Object = MibTableColumn
ccmSmtpServersAddrType = _CcmSmtpServersAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 22, 1, 1),
    _CcmSmtpServersAddrType_Type()
)
ccmSmtpServersAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmSmtpServersAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServersAddrType.setDescription("Address Type of the SMTP server.")


class _CcmSmtpServersAddr_Type(InetAddress):
    """Custom type ccmSmtpServersAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CcmSmtpServersAddr_Type.__name__ = "InetAddress"
_CcmSmtpServersAddr_Object = MibTableColumn
ccmSmtpServersAddr = _CcmSmtpServersAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 22, 1, 2),
    _CcmSmtpServersAddr_Type()
)
ccmSmtpServersAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmSmtpServersAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServersAddr.setReference("RFC 2821 - Simple Mail Transfer Protocol.")
if mibBuilder.loadTexts:
    ccmSmtpServersAddr.setDescription("Address of the SMTP server.")


class _CcmSmtpServersPort_Type(Unsigned32):
    """Custom type ccmSmtpServersPort based on Unsigned32"""
    defaultValue = 25

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CcmSmtpServersPort_Type.__name__ = "Unsigned32"
_CcmSmtpServersPort_Object = MibTableColumn
ccmSmtpServersPort = _CcmSmtpServersPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 22, 1, 3),
    _CcmSmtpServersPort_Type()
)
ccmSmtpServersPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmSmtpServersPort.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServersPort.setReference("RFC 2821 - Simple Mail Transfer Protocol.")
if mibBuilder.loadTexts:
    ccmSmtpServersPort.setDescription("Port of the SMTP server.")
_CcmSmtpServersStatus_Type = RowStatus
_CcmSmtpServersStatus_Object = MibTableColumn
ccmSmtpServersStatus = _CcmSmtpServersStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 22, 1, 4),
    _CcmSmtpServersStatus_Type()
)
ccmSmtpServersStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmSmtpServersStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServersStatus.setDescription("The status object used to manage the rows in this table. Objects in this conceptual row may not be modified while the value of this object is 'active'.")


class _CcmSmtpServersPriority_Type(Unsigned32):
    """Custom type ccmSmtpServersPriority based on Unsigned32"""
    defaultValue = 50

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CcmSmtpServersPriority_Type.__name__ = "Unsigned32"
_CcmSmtpServersPriority_Object = MibTableColumn
ccmSmtpServersPriority = _CcmSmtpServersPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 22, 1, 5),
    _CcmSmtpServersPriority_Type()
)
ccmSmtpServersPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmSmtpServersPriority.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServersPriority.setDescription("The priority of this entry relative to other entries. System will attempt to contact SMTP servers in the order of their priority values. For servers with different values of ccmSmtpServersPriority, the server with lowest value has highest priority. For servers with same value of ccmSmtpServersPriority the relative priority is determined by the system.")


class _CcmSmtpServersUseVrf_Type(CiscoVrfName):
    """Custom type ccmSmtpServersUseVrf based on CiscoVrfName"""
    defaultValue = OctetString("default")


_CcmSmtpServersUseVrf_Type.__name__ = "CiscoVrfName"
_CcmSmtpServersUseVrf_Object = MibTableColumn
ccmSmtpServersUseVrf = _CcmSmtpServersUseVrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 22, 1, 6),
    _CcmSmtpServersUseVrf_Type()
)
ccmSmtpServersUseVrf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmSmtpServersUseVrf.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServersUseVrf.setDescription("The Virtual Routing and Forwarding (VRF) domain configured for this SMTP server. A zero length string indicates that there is no VRF domain configured and the default VRF domain is used")
_CcmSysLogSeverity_Type = SyslogSeverity
_CcmSysLogSeverity_Object = MibScalar
ccmSysLogSeverity = _CcmSysLogSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 23),
    _CcmSysLogSeverity_Type()
)
ccmSysLogSeverity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmSysLogSeverity.setStatus("current")
if mibBuilder.loadTexts:
    ccmSysLogSeverity.setDescription("Different devices implementing this mib may use different criteria for issuing Call Home alerts. For the devices that issue Call Home alerts based on severity level of the syslog messages generated on the device, this object determines syslog severity levels beyond which a Call Home alert message will be issued. Any syslog message with a severity value greater than the value set for this object will be ignored by the agent. Note: severity numeric values increase as their severity decreases, e.g. error(4) is more severe than debug(8). For the devices that do not issue Call Home alerts based on syslog severity levels this object has no effect.")
_CcmEnableSmtpServerNotif_Type = TruthValue
_CcmEnableSmtpServerNotif_Object = MibScalar
ccmEnableSmtpServerNotif = _CcmEnableSmtpServerNotif_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 24),
    _CcmEnableSmtpServerNotif_Type()
)
ccmEnableSmtpServerNotif.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmEnableSmtpServerNotif.setStatus("current")
if mibBuilder.loadTexts:
    ccmEnableSmtpServerNotif.setDescription("This variable indicates whether the system produces the ccmSmtpServerFailNotif. A false value for this object will prevent ccmSmtpServerFailNotif notification being generated by the device.")
_CallHomeAlertGroupTypeTable_Object = MibTable
callHomeAlertGroupTypeTable = _CallHomeAlertGroupTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 25)
)
if mibBuilder.loadTexts:
    callHomeAlertGroupTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    callHomeAlertGroupTypeTable.setDescription("This table contains information about all the alert groups types supported in the system. An entry is created if a new alert group becomes available in the system. An entry is deleted if the alert group becomes unavailable.")
_CallHomeAlertGroupTypeEntry_Object = MibTableRow
callHomeAlertGroupTypeEntry = _CallHomeAlertGroupTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 25, 1)
)
callHomeAlertGroupTypeEntry.setIndexNames(
    (0, "CISCO-CALLHOME-MIB", "callHomeAlertGroupTypeIndex"),
)
if mibBuilder.loadTexts:
    callHomeAlertGroupTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    callHomeAlertGroupTypeEntry.setDescription("An entry containing information about a particular Call Home alert group type in the system.")


class _CallHomeAlertGroupTypeIndex_Type(Unsigned32):
    """Custom type callHomeAlertGroupTypeIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256),
    )


_CallHomeAlertGroupTypeIndex_Type.__name__ = "Unsigned32"
_CallHomeAlertGroupTypeIndex_Object = MibTableColumn
callHomeAlertGroupTypeIndex = _CallHomeAlertGroupTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 25, 1, 1),
    _CallHomeAlertGroupTypeIndex_Type()
)
callHomeAlertGroupTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    callHomeAlertGroupTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    callHomeAlertGroupTypeIndex.setDescription("This object represents the index corresponding to the particular alert group type configured in the system.")


class _CallHomeAlertGroupName_Type(SnmpAdminString):
    """Custom type callHomeAlertGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CallHomeAlertGroupName_Type.__name__ = "SnmpAdminString"
_CallHomeAlertGroupName_Object = MibTableColumn
callHomeAlertGroupName = _CallHomeAlertGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 25, 1, 2),
    _CallHomeAlertGroupName_Type()
)
callHomeAlertGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    callHomeAlertGroupName.setStatus("current")
if mibBuilder.loadTexts:
    callHomeAlertGroupName.setDescription("This object represents the name of alert group configured in the system.")
_CallHomeAlertGroupEnable_Type = TruthValue
_CallHomeAlertGroupEnable_Object = MibTableColumn
callHomeAlertGroupEnable = _CallHomeAlertGroupEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 25, 1, 3),
    _CallHomeAlertGroupEnable_Type()
)
callHomeAlertGroupEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeAlertGroupEnable.setStatus("current")
if mibBuilder.loadTexts:
    callHomeAlertGroupEnable.setDescription("This object enables or disables the alert group for the system. A value of 'true' for this object enables and a value of 'false' for this object disables the alert group. Call Home messages are generated only for those alert groups which are enabled in the system.")


class _CallHomeAlertGroupCapability_Type(Bits):
    """Custom type callHomeAlertGroupCapability based on Bits"""
    namedValues = NamedValues(
        *(("callHomeMessageSeverity", 0),
          ("periodic", 1),
          ("regularExpression", 2),
          ("event", 3),
          ("onDemand", 4),
          ("onDemandPerEntity", 5),
          ("periodicHourly", 6),
          ("periodicMinutes", 7))
    )

_CallHomeAlertGroupCapability_Type.__name__ = "Bits"
_CallHomeAlertGroupCapability_Object = MibTableColumn
callHomeAlertGroupCapability = _CallHomeAlertGroupCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 25, 1, 4),
    _CallHomeAlertGroupCapability_Type()
)
callHomeAlertGroupCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    callHomeAlertGroupCapability.setStatus("current")
if mibBuilder.loadTexts:
    callHomeAlertGroupCapability.setDescription("This object indicates the method used by alert group to generate Call Home messages. callHomeMessageSeverity - Call Home alert is generated based only on the level of severity. periodic - Call Home alert is generated periodically. regularExpression - Call Home alert is generated based on the configured regular expression. event - Call Home alert is generated based on change event. onDemand - Call Home alert is generated at user request. onDemandPerEntity - Call Home alert is generated for specific entities at user request. periodicHourly - Call Home alert is generated hourly. periodicMinutes - Call Home alert is generated periodically after specified number of minutes.")
_CallHomeSwInventoryTable_Object = MibTable
callHomeSwInventoryTable = _CallHomeSwInventoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 26)
)
if mibBuilder.loadTexts:
    callHomeSwInventoryTable.setStatus("current")
if mibBuilder.loadTexts:
    callHomeSwInventoryTable.setDescription("This table contains inventory information about all the software services currently enabled in the system. When a software service is disabled from the system, all the entries corresponds to that software service will be deleted automatically from the table.")
_CallHomeSwInventoryEntry_Object = MibTableRow
callHomeSwInventoryEntry = _CallHomeSwInventoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 26, 1)
)
callHomeSwInventoryEntry.setIndexNames(
    (0, "CISCO-CALLHOME-MIB", "callHomeSwServiceName"),
    (0, "CISCO-CALLHOME-MIB", "callHomeInventoryNVPairIndex"),
)
if mibBuilder.loadTexts:
    callHomeSwInventoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    callHomeSwInventoryEntry.setDescription("An entry containing information about the name value pair for a particular software service enabled in the system.")


class _CallHomeSwServiceName_Type(SnmpAdminString):
    """Custom type callHomeSwServiceName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CallHomeSwServiceName_Type.__name__ = "SnmpAdminString"
_CallHomeSwServiceName_Object = MibTableColumn
callHomeSwServiceName = _CallHomeSwServiceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 26, 1, 1),
    _CallHomeSwServiceName_Type()
)
callHomeSwServiceName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    callHomeSwServiceName.setStatus("current")
if mibBuilder.loadTexts:
    callHomeSwServiceName.setDescription("This object represents the name of software service enabled in the system.")


class _CallHomeInventoryNVPairIndex_Type(Unsigned32):
    """Custom type callHomeInventoryNVPairIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256),
    )


_CallHomeInventoryNVPairIndex_Type.__name__ = "Unsigned32"
_CallHomeInventoryNVPairIndex_Object = MibTableColumn
callHomeInventoryNVPairIndex = _CallHomeInventoryNVPairIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 26, 1, 2),
    _CallHomeInventoryNVPairIndex_Type()
)
callHomeInventoryNVPairIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    callHomeInventoryNVPairIndex.setStatus("current")
if mibBuilder.loadTexts:
    callHomeInventoryNVPairIndex.setDescription("This object represents the index corresponds to the name value pair for a particular software service enabled in the system. The name value pair is a 'tuple' of (inventory info-name, and inventory info-value) and this object uniquely identifies a value of the tuple, for a particular software service enabled in the system.")


class _CallHomeInventoryInfoName_Type(OctetString):
    """Custom type callHomeInventoryInfoName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1024),
    )


_CallHomeInventoryInfoName_Type.__name__ = "OctetString"
_CallHomeInventoryInfoName_Object = MibTableColumn
callHomeInventoryInfoName = _CallHomeInventoryInfoName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 26, 1, 3),
    _CallHomeInventoryInfoName_Type()
)
callHomeInventoryInfoName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    callHomeInventoryInfoName.setStatus("current")
if mibBuilder.loadTexts:
    callHomeInventoryInfoName.setDescription("This object represents the name of a feature , for a particular software service enabled in the system. For example, the value of this object could be 'number of VSAN' for the software service 'vsan_manager'.")


class _CallHomeInventoryInfoValue_Type(OctetString):
    """Custom type callHomeInventoryInfoValue based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1024),
    )


_CallHomeInventoryInfoValue_Type.__name__ = "OctetString"
_CallHomeInventoryInfoValue_Object = MibTableColumn
callHomeInventoryInfoValue = _CallHomeInventoryInfoValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 26, 1, 4),
    _CallHomeInventoryInfoValue_Type()
)
callHomeInventoryInfoValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    callHomeInventoryInfoValue.setStatus("current")
if mibBuilder.loadTexts:
    callHomeInventoryInfoValue.setDescription("This object represents the value for the feature name specified in the corresponding instance of 'callHomeInventroyInfoName' object. For example, the value of this object could be '10' for the corresponding instance of 'callHomeInventroyInfoName' object with value 'number of VSAN'.")


class _CcmPeriodicSwInventoryMsgEnable_Type(TruthValue):
    """Custom type ccmPeriodicSwInventoryMsgEnable based on TruthValue"""
    defaultValue = 1


_CcmPeriodicSwInventoryMsgEnable_Type.__name__ = "TruthValue"
_CcmPeriodicSwInventoryMsgEnable_Object = MibScalar
ccmPeriodicSwInventoryMsgEnable = _CcmPeriodicSwInventoryMsgEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 27),
    _CcmPeriodicSwInventoryMsgEnable_Type()
)
ccmPeriodicSwInventoryMsgEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmPeriodicSwInventoryMsgEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmPeriodicSwInventoryMsgEnable.setDescription("This object enables/disables the sending of periodic software inventory Call Home message on the system.")


class _CcmPeriodicSwInventoryTimeFrame_Type(Unsigned32):
    """Custom type ccmPeriodicSwInventoryTimeFrame based on Unsigned32"""
    defaultValue = 7

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 30),
    )


_CcmPeriodicSwInventoryTimeFrame_Type.__name__ = "Unsigned32"
_CcmPeriodicSwInventoryTimeFrame_Object = MibScalar
ccmPeriodicSwInventoryTimeFrame = _CcmPeriodicSwInventoryTimeFrame_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 28),
    _CcmPeriodicSwInventoryTimeFrame_Type()
)
ccmPeriodicSwInventoryTimeFrame.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmPeriodicSwInventoryTimeFrame.setStatus("current")
if mibBuilder.loadTexts:
    ccmPeriodicSwInventoryTimeFrame.setUnits("days")
if mibBuilder.loadTexts:
    ccmPeriodicSwInventoryTimeFrame.setDescription("This object represents the time frame for sending the periodic software inventory Call Home message, if the periodic software inventory is enabled on the system i.e., the value of 'ccmPeriodicSwInventoryMsgEnable' object is set to 'true'.")


class _CcmMsgThrottlingEnable_Type(TruthValue):
    """Custom type ccmMsgThrottlingEnable based on TruthValue"""
    defaultValue = 1


_CcmMsgThrottlingEnable_Type.__name__ = "TruthValue"
_CcmMsgThrottlingEnable_Object = MibScalar
ccmMsgThrottlingEnable = _CcmMsgThrottlingEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 29),
    _CcmMsgThrottlingEnable_Type()
)
ccmMsgThrottlingEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmMsgThrottlingEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmMsgThrottlingEnable.setDescription("This object enables/disables the message throttling mechanism implemented on the system. The message throttling mechanism limits the number of Call Home messages for a alert type, sent with in a time frame. The maximum number of Call Home alert messages that can be sent out for a particular alert type is '30' in a time frame of 2 hours. That means, if the number of message sent exceeds the maximum limit (30), with in the given time frame (2 hours) then any further messages for that alert type will be discarded within that time frame. Only 30 messages for each alert type will be sent until 2 hours from the time the first message was sent. In case 2 hours has already elapsed since the first such message was sent, then time frame and the count for the number of messages will be reset to '0'.")
_CcmCallHomeAlertGroupCfg_ObjectIdentity = ObjectIdentity
ccmCallHomeAlertGroupCfg = _CcmCallHomeAlertGroupCfg_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30)
)
_CcmSeverityAlertGroupTable_Object = MibTable
ccmSeverityAlertGroupTable = _CcmSeverityAlertGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 1)
)
if mibBuilder.loadTexts:
    ccmSeverityAlertGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmSeverityAlertGroupTable.setDescription("A list of severity type alert groups which are currently configured for each of the profiles in the device. An entry is created if a configured alert group whose callHomeAlertGroupCapability has 'callHomeMessageSeverity'. An entry is deleted if the destination profile unsubscribes an severity based alert group.")
_CcmSeverityAlertGroupEntry_Object = MibTableRow
ccmSeverityAlertGroupEntry = _CcmSeverityAlertGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 1, 1)
)
ccmSeverityAlertGroupEntry.setIndexNames(
    (0, "CISCO-CALLHOME-MIB", "callHomeDestProfileName"),
    (0, "CISCO-CALLHOME-MIB", "callHomeAlertGroupTypeIndex"),
)
if mibBuilder.loadTexts:
    ccmSeverityAlertGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmSeverityAlertGroupEntry.setDescription("An entry containing severity configuration information for a particular alert group in a profile.")


class _CcmAlertGroupSeverity_Type(CallHomeMsgLevel):
    """Custom type ccmAlertGroupSeverity based on CallHomeMsgLevel"""
    defaultValue = 1


_CcmAlertGroupSeverity_Type.__name__ = "CallHomeMsgLevel"
_CcmAlertGroupSeverity_Object = MibTableColumn
ccmAlertGroupSeverity = _CcmAlertGroupSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 1, 1, 1),
    _CcmAlertGroupSeverity_Type()
)
ccmAlertGroupSeverity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmAlertGroupSeverity.setStatus("current")
if mibBuilder.loadTexts:
    ccmAlertGroupSeverity.setDescription("This object specifies the minimum severity level, associated with alert group for a destination profile. Call Home alert messages for this alert group with severity level lower than one configured for this object will not be issued by the system. The default severity level is 'debug', which means all the alert messages for an alert group will be issued.")
_CcmPeriodicAlertGroupTable_Object = MibTable
ccmPeriodicAlertGroupTable = _CcmPeriodicAlertGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 2)
)
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupTable.setDescription("A list of periodic type alert groups which are currently configured in the device. An entry is created if a configured alert group whose callHomeAlertGroupCapability has 'periodic'. An entry is deleted if the destination profile unsubscribes an periodic alert group.")
_CcmPeriodicAlertGroupEntry_Object = MibTableRow
ccmPeriodicAlertGroupEntry = _CcmPeriodicAlertGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 2, 1)
)
ccmPeriodicAlertGroupEntry.setIndexNames(
    (0, "CISCO-CALLHOME-MIB", "callHomeDestProfileName"),
    (0, "CISCO-CALLHOME-MIB", "callHomeAlertGroupTypeIndex"),
)
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupEntry.setDescription("An entry containing periodic configuration information for a particular alert group in a profile.")


class _CcmPeriodicAlertGroupInterval_Type(Integer32):
    """Custom type ccmPeriodicAlertGroupInterval based on Integer32"""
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
        *(("daily", 1),
          ("weekly", 2),
          ("monthly", 3),
          ("hourly", 4),
          ("minutes", 5))
    )


_CcmPeriodicAlertGroupInterval_Type.__name__ = "Integer32"
_CcmPeriodicAlertGroupInterval_Object = MibTableColumn
ccmPeriodicAlertGroupInterval = _CcmPeriodicAlertGroupInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 2, 1, 1),
    _CcmPeriodicAlertGroupInterval_Type()
)
ccmPeriodicAlertGroupInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupInterval.setStatus("current")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupInterval.setDescription("This object specifies the type of periodic configuration for this alert group. This object is only instantiated when the value of corresponding instance of ccmPeriodicAlertGroupEnable is 'true'. A value of 'daily' indicates that periodic message will be generated everyday at time specified by the objects ccmPeriodicAlertGroupHour and ccmPeriodicAlertGroupMinute. A value of 'weekly' indicates that periodic message will be generated once every week on the day specified by the object ccmPeriodicAlertGroupDayOfWeek and at the time specified by the objects ccmPeriodicAlertGroupHour and ccmPeriodicAlertGroupMinute. A value of 'monthly' indicates that periodic message will be generated once every month on day of the month specified by the object ccmPeriodicAlertGroupDayOfMonth and at time specified by the objects ccmPeriodicAlertGroupHour and ccmPeriodicAlertGroupMinute. A value of 'hourly' indicates that periodic messages will be generated once every hour. ccmPeriodicAlertGroupMinute specifies the minute of hour at which the hourly message is generated. A value of 'minutes' indicates that a message will be generated periodically after the interval specified in ccmPeriodicAlertGroupIntervalMinutes expires.")


class _CcmPeriodicAlertGroupDayOfWeek_Type(Integer32):
    """Custom type ccmPeriodicAlertGroupDayOfWeek based on Integer32"""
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
              7)
        )
    )
    namedValues = NamedValues(
        *(("sunday", 1),
          ("monday", 2),
          ("tuesday", 3),
          ("wednesday", 4),
          ("thursday", 5),
          ("friday", 6),
          ("saturday", 7))
    )


_CcmPeriodicAlertGroupDayOfWeek_Type.__name__ = "Integer32"
_CcmPeriodicAlertGroupDayOfWeek_Object = MibTableColumn
ccmPeriodicAlertGroupDayOfWeek = _CcmPeriodicAlertGroupDayOfWeek_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 2, 1, 2),
    _CcmPeriodicAlertGroupDayOfWeek_Type()
)
ccmPeriodicAlertGroupDayOfWeek.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupDayOfWeek.setStatus("current")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupDayOfWeek.setDescription("This object specifies the day of the week on which user wishes to receive periodic Call Home alert messages for this entry. This object is only instantiated when the value of corresponding instance of ccmPeriodicAlertGroupEnable is 'true' and the value of corresponding instance of ccmPeriodicAlertGroupInterval is 'weekly'.")


class _CcmPeriodicAlertGroupDayOfMonth_Type(Unsigned32):
    """Custom type ccmPeriodicAlertGroupDayOfMonth based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 31),
    )


_CcmPeriodicAlertGroupDayOfMonth_Type.__name__ = "Unsigned32"
_CcmPeriodicAlertGroupDayOfMonth_Object = MibTableColumn
ccmPeriodicAlertGroupDayOfMonth = _CcmPeriodicAlertGroupDayOfMonth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 2, 1, 3),
    _CcmPeriodicAlertGroupDayOfMonth_Type()
)
ccmPeriodicAlertGroupDayOfMonth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupDayOfMonth.setStatus("current")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupDayOfMonth.setDescription("This object specifies the day of the month on which user wishes to receive periodic Call Home alert messages for this entry. If the day specified is beyond the last day of a month, the alert message will be generated on the last day of that month. This object is only instantiated when the value of corresponding instance of ccmPeriodicAlertGroupEnable is 'true' and the value of corresponding instance of ccmPeriodicAlertGroupInterval is 'monthly'.")


class _CcmPeriodicAlertGroupHour_Type(Unsigned32):
    """Custom type ccmPeriodicAlertGroupHour based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_CcmPeriodicAlertGroupHour_Type.__name__ = "Unsigned32"
_CcmPeriodicAlertGroupHour_Object = MibTableColumn
ccmPeriodicAlertGroupHour = _CcmPeriodicAlertGroupHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 2, 1, 4),
    _CcmPeriodicAlertGroupHour_Type()
)
ccmPeriodicAlertGroupHour.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupHour.setStatus("current")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupHour.setDescription("This object specifies the hours component of time (24 hour format) at which the daily/weekly/monthly periodic Call Home alert messages will be generated for this entry. This object is only instantiated when the value of corresponding instance of ccmPeriodicAlertGroupEnable is 'true'.")


class _CcmPeriodicAlertGroupMinute_Type(Unsigned32):
    """Custom type ccmPeriodicAlertGroupMinute based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_CcmPeriodicAlertGroupMinute_Type.__name__ = "Unsigned32"
_CcmPeriodicAlertGroupMinute_Object = MibTableColumn
ccmPeriodicAlertGroupMinute = _CcmPeriodicAlertGroupMinute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 2, 1, 5),
    _CcmPeriodicAlertGroupMinute_Type()
)
ccmPeriodicAlertGroupMinute.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupMinute.setStatus("current")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupMinute.setDescription("This object specifies the minutes component of time at which the hourly/daily/weekly/monthly periodic Call Home alert messages will be generated for this entry. This object is only instantiated when the value of corresponding instance of ccmPeriodicAlertGroupEnable is 'true'.")


class _CcmPeriodicAlertGroupEnable_Type(TruthValue):
    """Custom type ccmPeriodicAlertGroupEnable based on TruthValue"""
    defaultValue = 2


_CcmPeriodicAlertGroupEnable_Type.__name__ = "TruthValue"
_CcmPeriodicAlertGroupEnable_Object = MibTableColumn
ccmPeriodicAlertGroupEnable = _CcmPeriodicAlertGroupEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 2, 1, 6),
    _CcmPeriodicAlertGroupEnable_Type()
)
ccmPeriodicAlertGroupEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupEnable.setDescription("This object specifies whether sending Call Home messages periodically is enabled.")


class _CcmPeriodicAlertGroupIntervalMinutes_Type(Unsigned32):
    """Custom type ccmPeriodicAlertGroupIntervalMinutes based on Unsigned32"""
    defaultValue = 60


_CcmPeriodicAlertGroupIntervalMinutes_Type.__name__ = "Unsigned32"
_CcmPeriodicAlertGroupIntervalMinutes_Object = MibTableColumn
ccmPeriodicAlertGroupIntervalMinutes = _CcmPeriodicAlertGroupIntervalMinutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 2, 1, 7),
    _CcmPeriodicAlertGroupIntervalMinutes_Type()
)
ccmPeriodicAlertGroupIntervalMinutes.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupIntervalMinutes.setStatus("current")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupIntervalMinutes.setUnits("minutes")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupIntervalMinutes.setDescription("This object specifies the number of minutes after which periodic message will be generated for this entry. This object is only instantiated for the alert groups for which callHomeAlertGroupCapability has the 'periodicMinutes' bit set and the ccmPeriodicAlertGroupInterval is 'minutes'.")
_CcmMaxSyslogAlertGroupPatterns_Type = Unsigned32
_CcmMaxSyslogAlertGroupPatterns_Object = MibScalar
ccmMaxSyslogAlertGroupPatterns = _CcmMaxSyslogAlertGroupPatterns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 3),
    _CcmMaxSyslogAlertGroupPatterns_Type()
)
ccmMaxSyslogAlertGroupPatterns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmMaxSyslogAlertGroupPatterns.setStatus("current")
if mibBuilder.loadTexts:
    ccmMaxSyslogAlertGroupPatterns.setDescription("The object dictates the maximum number of entries in the ccmPatternAlertGroupTable which may be created with same value for index callHomeDestProfileName. A value of zero for this object indicates that there is no limitation on maximum number of entries that can be created in this table with same value of callHomeDestProfileName.")
_CcmPatternAlertGroupTable_Object = MibTable
ccmPatternAlertGroupTable = _CcmPatternAlertGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 4)
)
if mibBuilder.loadTexts:
    ccmPatternAlertGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmPatternAlertGroupTable.setDescription("A list of pattern used by the pattern type alert groups which are currently configured in the device. An entry is created if a configured alert group whose callHomeAlertGroupCapability has 'regularExpression'. An entry is deleted if the destination profile unsubscribes a pattern based alert group. Additional entry can also be created through ccmPatternAlertGroupStatus. Deleting all the entries for a destination profile alert group combination will result in profile unsubscribing to that alert group.")
_CcmPatternAlertGroupEntry_Object = MibTableRow
ccmPatternAlertGroupEntry = _CcmPatternAlertGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 4, 1)
)
ccmPatternAlertGroupEntry.setIndexNames(
    (0, "CISCO-CALLHOME-MIB", "callHomeDestProfileName"),
    (0, "CISCO-CALLHOME-MIB", "callHomeAlertGroupTypeIndex"),
    (1, "CISCO-CALLHOME-MIB", "ccmAlertGroupPattern"),
)
if mibBuilder.loadTexts:
    ccmPatternAlertGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmPatternAlertGroupEntry.setDescription("An entry containing properties for a pattern which is used to match against system syslog messages.")


class _CcmAlertGroupPattern_Type(SnmpAdminString):
    """Custom type ccmAlertGroupPattern based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CcmAlertGroupPattern_Type.__name__ = "SnmpAdminString"
_CcmAlertGroupPattern_Object = MibTableColumn
ccmAlertGroupPattern = _CcmAlertGroupPattern_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 4, 1, 1),
    _CcmAlertGroupPattern_Type()
)
ccmAlertGroupPattern.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmAlertGroupPattern.setStatus("current")
if mibBuilder.loadTexts:
    ccmAlertGroupPattern.setDescription("The object contains a regular expression. Regular Expressions: ------------------- A regular expression is a pattern (a phrase, number, or more complex pattern): Regular expressions are case sensitive and allow for complex matching requirements. Simple regular expressions include entries like Serial, misses, or 138. Complex regular expressions include entries like 00210... , (is ), or [Oo]utput. Some Practical examples of regular expressions: ---------------------------------------------- The examples correspond with the various ways that you can use regular expressions in your configurations. For example, syslog messages on IOS look as follows: a. -- 2004 Jul 21 13:26:55 %SYS-5-REDUNDANTCLOCK_OK: Redundant clock recovered b. -- 2004 Jul 21 13:26:59 %SYS-5-REDUNDANTCLOCK_FAIL: Redundant clock failed c. -- 2004 Jul 26 16:53:47 %MGMT-5-LOGIN_FAIL:User failed to log in from 171.69.48.75 via Telnet - max attempt reached A pattern of REDUNDANTCLOCK.* would cause all the syslogs with severity greater than specified by ccmProfileAlertGroupSeverity and having a pattern REDUNDANTCLOCK followed by REDUNDANTCLOCK followed by any number of occurrences (*) of any character (.) resulting in corresponding Call Home messages being generated for syslog alert group. So both messages a and b in above examples will be resulting in issuance of Call Home messages for the pattern REDUNDANTCLOCK.*. Next, a pattern of ^Telnet would cause all the syslogs with severity greater than specified by ccmProfileAlertGroupSeverity and having a string starting and with Telnet resulting in corresponding Call Home messages being generated for syslog alert group. A pattern of LOGIN_FAIL$ would cause all the syslogs with severity greater than specified by ccmProfileAlertGroupSeverity and having a string ending in LOGIN_FAIL resulting in corresponding Call Home messages being generated for syslog alert group.")


class _CcmPatternAlertGroupSeverity_Type(CallHomeMsgLevel):
    """Custom type ccmPatternAlertGroupSeverity based on CallHomeMsgLevel"""
    defaultValue = 1


_CcmPatternAlertGroupSeverity_Type.__name__ = "CallHomeMsgLevel"
_CcmPatternAlertGroupSeverity_Object = MibTableColumn
ccmPatternAlertGroupSeverity = _CcmPatternAlertGroupSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 4, 1, 2),
    _CcmPatternAlertGroupSeverity_Type()
)
ccmPatternAlertGroupSeverity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmPatternAlertGroupSeverity.setStatus("current")
if mibBuilder.loadTexts:
    ccmPatternAlertGroupSeverity.setDescription("This object specifies the severity level, used for filtering Call Home messages in conjunction with ccmAlertGroupPattern to be issued to destinations associated with this entry. Call Home alert messages for this alert group, with severity level lower than one configured for this object will not be issued by the system. The default severity level is 'debug', which means all the alert messages will be sent.")


class _CcmPatternAlertGroupStorage_Type(StorageType):
    """Custom type ccmPatternAlertGroupStorage based on StorageType"""
    defaultValue = 2


_CcmPatternAlertGroupStorage_Type.__name__ = "StorageType"
_CcmPatternAlertGroupStorage_Object = MibTableColumn
ccmPatternAlertGroupStorage = _CcmPatternAlertGroupStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 4, 1, 3),
    _CcmPatternAlertGroupStorage_Type()
)
ccmPatternAlertGroupStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmPatternAlertGroupStorage.setStatus("current")
if mibBuilder.loadTexts:
    ccmPatternAlertGroupStorage.setDescription("The storage type for this conceptual row.")
_CcmPatternAlertGroupStatus_Type = RowStatus
_CcmPatternAlertGroupStatus_Object = MibTableColumn
ccmPatternAlertGroupStatus = _CcmPatternAlertGroupStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 4, 1, 4),
    _CcmPatternAlertGroupStatus_Type()
)
ccmPatternAlertGroupStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccmPatternAlertGroupStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmPatternAlertGroupStatus.setDescription("Object to manage creation and deletion of rows in this table.")


class _CallHomeUserDefMaxCmds_Type(Unsigned32):
    """Custom type callHomeUserDefMaxCmds based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CallHomeUserDefMaxCmds_Type.__name__ = "Unsigned32"
_CallHomeUserDefMaxCmds_Object = MibScalar
callHomeUserDefMaxCmds = _CallHomeUserDefMaxCmds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 5),
    _CallHomeUserDefMaxCmds_Type()
)
callHomeUserDefMaxCmds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    callHomeUserDefMaxCmds.setStatus("current")
if mibBuilder.loadTexts:
    callHomeUserDefMaxCmds.setDescription("The maximum number of CLI commands that the system supports in the callHomeUserDefCmdTable for a particular alert group type represented by the callHomeAlertGroupTypeIndex object. A value of zero for this object indicates that the number of CLI commands system supports for a particular alert group type is only limited by resources available on system.")
_CallHomeUserDefCmdTable_Object = MibTable
callHomeUserDefCmdTable = _CallHomeUserDefCmdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 6)
)
if mibBuilder.loadTexts:
    callHomeUserDefCmdTable.setStatus("current")
if mibBuilder.loadTexts:
    callHomeUserDefCmdTable.setDescription("Call Home alert messages are sent with output of some pre-defined commands run in the system. This table provides an option for the user to specify a CLI(Command Line Interface) command or set of CLI commands to be executed when some important failures occur in the system, and whose output should be sent with the Call Home alert messages. The user should associate these commands with an alert group type. Whenever an alert message is to be sent, the Call Home server would find out if any commands are specified by the user for the alert group associated with the alert message, and attach the output of those commands in the Call Home alert message. This table contains information about all the user specified CLI commands for the alert groups types supported in the system. GLOSSARY : CLI - Command Line Interface provided by the system.")
_CallHomeUserDefCmdEntry_Object = MibTableRow
callHomeUserDefCmdEntry = _CallHomeUserDefCmdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 6, 1)
)
callHomeUserDefCmdEntry.setIndexNames(
    (0, "CISCO-CALLHOME-MIB", "callHomeAlertGroupTypeIndex"),
    (0, "CISCO-CALLHOME-MIB", "callHomeUserDefCmdIndex"),
)
if mibBuilder.loadTexts:
    callHomeUserDefCmdEntry.setStatus("current")
if mibBuilder.loadTexts:
    callHomeUserDefCmdEntry.setDescription("An entry containing information about a user specified CLI command for a Call Home alert group type in the system. The index object 'callHomeAlertGroupTypeIndex' represents the alert group type to which the user specified CLI command should be associated. User can not configure any CLI commands for a callHomeAlertGroupTypeIndex, whose corresponding instance callHomeAlertGroupName object is configured with value 'Cisco-TAC'.")
_CallHomeUserDefCmdIndex_Type = Unsigned32
_CallHomeUserDefCmdIndex_Object = MibTableColumn
callHomeUserDefCmdIndex = _CallHomeUserDefCmdIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 6, 1, 1),
    _CallHomeUserDefCmdIndex_Type()
)
callHomeUserDefCmdIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    callHomeUserDefCmdIndex.setStatus("current")
if mibBuilder.loadTexts:
    callHomeUserDefCmdIndex.setDescription("An arbitrary integer identifying the user specified CLI command for a particular callHomeAlertGroupTypeIndex.")


class _CallHomeUserDefCmdName_Type(SnmpAdminString):
    """Custom type callHomeUserDefCmdName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CallHomeUserDefCmdName_Type.__name__ = "SnmpAdminString"
_CallHomeUserDefCmdName_Object = MibTableColumn
callHomeUserDefCmdName = _CallHomeUserDefCmdName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 6, 1, 2),
    _CallHomeUserDefCmdName_Type()
)
callHomeUserDefCmdName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    callHomeUserDefCmdName.setStatus("current")
if mibBuilder.loadTexts:
    callHomeUserDefCmdName.setDescription("This object represents a CLI command to be executed and whose output should be sent with the Call Home alert message. The implementation of this object does not do any syntax or semantic validation of the CLI command specified as a value of the object. The value of this object can not be modified when the value of the corresponding instance of 'callHomeUserDefCmdRowStatus' is 'active'. To modify the value this object the corresponding entry must be deleted and re-created with new value for this object.")
_CallHomeUserDefCmdRowStatus_Type = RowStatus
_CallHomeUserDefCmdRowStatus_Object = MibTableColumn
callHomeUserDefCmdRowStatus = _CallHomeUserDefCmdRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 6, 1, 3),
    _CallHomeUserDefCmdRowStatus_Type()
)
callHomeUserDefCmdRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    callHomeUserDefCmdRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    callHomeUserDefCmdRowStatus.setDescription("Status of this row.")
_CcmEventAlertGroupTable_Object = MibTable
ccmEventAlertGroupTable = _CcmEventAlertGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 7)
)
if mibBuilder.loadTexts:
    ccmEventAlertGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventAlertGroupTable.setDescription("A list of event type alerts groups which are currently configured in the device. An entry is created if a configured alert group whose callHomeAlertGroupCapability has 'event'. An entry is deleted if the destination profile unsubscribes an event alert group.")
_CcmEventAlertGroupEntry_Object = MibTableRow
ccmEventAlertGroupEntry = _CcmEventAlertGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 7, 1)
)
ccmEventAlertGroupEntry.setIndexNames(
    (0, "CISCO-CALLHOME-MIB", "callHomeDestProfileName"),
    (0, "CISCO-CALLHOME-MIB", "callHomeAlertGroupTypeIndex"),
)
if mibBuilder.loadTexts:
    ccmEventAlertGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventAlertGroupEntry.setDescription("An entry containing configuration information about the 'event' alert group configured for a profile.")


class _CcmEventAlertGroupEnable_Type(TruthValue):
    """Custom type ccmEventAlertGroupEnable based on TruthValue"""
    defaultValue = 1


_CcmEventAlertGroupEnable_Type.__name__ = "TruthValue"
_CcmEventAlertGroupEnable_Object = MibTableColumn
ccmEventAlertGroupEnable = _CcmEventAlertGroupEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 7, 1, 1),
    _CcmEventAlertGroupEnable_Type()
)
ccmEventAlertGroupEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmEventAlertGroupEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventAlertGroupEnable.setDescription("This object specifies whether sending Call Home messages based on alert group event is enabled.")
_CcmEventAlertGroupOperSeverity_Type = CallHomeMsgLevel
_CcmEventAlertGroupOperSeverity_Object = MibTableColumn
ccmEventAlertGroupOperSeverity = _CcmEventAlertGroupOperSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 30, 7, 1, 2),
    _CcmEventAlertGroupOperSeverity_Type()
)
ccmEventAlertGroupOperSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmEventAlertGroupOperSeverity.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventAlertGroupOperSeverity.setDescription("This object indicates the severity level used in the Call Home messages.")
_CcmCallHomeProfileTestControl_ObjectIdentity = ObjectIdentity
ccmCallHomeProfileTestControl = _CcmCallHomeProfileTestControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 31)
)
_CcmDestProfileTestTable_Object = MibTable
ccmDestProfileTestTable = _CcmDestProfileTestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 31, 1)
)
if mibBuilder.loadTexts:
    ccmDestProfileTestTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmDestProfileTestTable.setDescription("This table lists status information about the profiles configured on this device. An entry will be created in this table, for each destination profile configured in callHomeDestProfileTable. An entry will be deleted from this table if a destination profile is removed from callHomeDestProfileTable.")
_CcmDestProfileTestEntry_Object = MibTableRow
ccmDestProfileTestEntry = _CcmDestProfileTestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 31, 1, 1)
)
ccmDestProfileTestEntry.setIndexNames(
    (0, "CISCO-CALLHOME-MIB", "callHomeDestProfileName"),
)
if mibBuilder.loadTexts:
    ccmDestProfileTestEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmDestProfileTestEntry.setDescription("An entry containing control and status information pertaining to test on a destination profile.")
_CcmDestProfileTestTrigger_Type = TruthValue
_CcmDestProfileTestTrigger_Object = MibTableColumn
ccmDestProfileTestTrigger = _CcmDestProfileTestTrigger_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 31, 1, 1, 1),
    _CcmDestProfileTestTrigger_Type()
)
ccmDestProfileTestTrigger.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmDestProfileTestTrigger.setStatus("current")
if mibBuilder.loadTexts:
    ccmDestProfileTestTrigger.setDescription("This object acts as a trigger by which the generation of test message for a profile can be triggered. Setting this object to 'true' will cause system to generate a test message for a corresponding destination profile. Setting this object to 'false' has no effect. When read, this object always returns 'false'.")
_CcmDestProfileTestMessage_Type = SnmpAdminString
_CcmDestProfileTestMessage_Object = MibTableColumn
ccmDestProfileTestMessage = _CcmDestProfileTestMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 31, 1, 1, 2),
    _CcmDestProfileTestMessage_Type()
)
ccmDestProfileTestMessage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmDestProfileTestMessage.setStatus("current")
if mibBuilder.loadTexts:
    ccmDestProfileTestMessage.setDescription("This object specifies the content of the message used for the test operation. If this object contains zero-length string, a default test message will be used.")


class _CcmDestProfileTestStatus_Type(Integer32):
    """Custom type ccmDestProfileTestStatus based on Integer32"""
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
        *(("unknown", 1),
          ("successful", 2),
          ("inprogress", 3),
          ("failed", 4))
    )


_CcmDestProfileTestStatus_Type.__name__ = "Integer32"
_CcmDestProfileTestStatus_Object = MibTableColumn
ccmDestProfileTestStatus = _CcmDestProfileTestStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 31, 1, 1, 3),
    _CcmDestProfileTestStatus_Type()
)
ccmDestProfileTestStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmDestProfileTestStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccmDestProfileTestStatus.setDescription("This object provides the status of the last test triggered for this destination profile. unknown (1) - unknown successful (2) - successful inprogress (3) - action in progress failed (4) - failed If the value of this object is 'failed', then the ccmDestProfileTestFailureCause provides the cause for the failure. Management stations could read value of this object after a successful set to the ccmDestProfileTestTrigger object to find out the result of the test.")
_CcmDestProfileTestFailureCause_Type = SnmpAdminString
_CcmDestProfileTestFailureCause_Object = MibTableColumn
ccmDestProfileTestFailureCause = _CcmDestProfileTestFailureCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 31, 1, 1, 4),
    _CcmDestProfileTestFailureCause_Type()
)
ccmDestProfileTestFailureCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmDestProfileTestFailureCause.setStatus("current")
if mibBuilder.loadTexts:
    ccmDestProfileTestFailureCause.setDescription("This object provides the failure cause for the last test performed on this profile. Note that this object is valid only if value of ccmDestProfileTestStatus is 'failed'.")
_CcmCallHomeNotifConfig_ObjectIdentity = ObjectIdentity
ccmCallHomeNotifConfig = _CcmCallHomeNotifConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 32)
)
_CcmSmtpMsgSendFailNotifEnable_Type = TruthValue
_CcmSmtpMsgSendFailNotifEnable_Object = MibScalar
ccmSmtpMsgSendFailNotifEnable = _CcmSmtpMsgSendFailNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 32, 1),
    _CcmSmtpMsgSendFailNotifEnable_Type()
)
ccmSmtpMsgSendFailNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmSmtpMsgSendFailNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpMsgSendFailNotifEnable.setDescription("This variable controls generation of ccmSmtpMsgSendFailNotif. A value of 'true' for this object will enable ccmSmtpMsgSendFailNotif notification on the system. A value of 'false' for this object will disable ccmSmtpMsgSendFailNotif notification on the system.")
_CcmPeriodicSwInventoryCfg_ObjectIdentity = ObjectIdentity
ccmPeriodicSwInventoryCfg = _CcmPeriodicSwInventoryCfg_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 33)
)


class _CcmPeriodicSwInventoryTimeOfDay_Type(SnmpAdminString):
    """Custom type ccmPeriodicSwInventoryTimeOfDay based on SnmpAdminString"""
    defaultValue = OctetString("08:00")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(5, 5),
    )
    fixed_length = 5


_CcmPeriodicSwInventoryTimeOfDay_Type.__name__ = "SnmpAdminString"
_CcmPeriodicSwInventoryTimeOfDay_Object = MibScalar
ccmPeriodicSwInventoryTimeOfDay = _CcmPeriodicSwInventoryTimeOfDay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 33, 1),
    _CcmPeriodicSwInventoryTimeOfDay_Type()
)
ccmPeriodicSwInventoryTimeOfDay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmPeriodicSwInventoryTimeOfDay.setStatus("current")
if mibBuilder.loadTexts:
    ccmPeriodicSwInventoryTimeOfDay.setDescription("This object represents the time of day for sending the periodic software inventory Call Home message, if the periodic software inventory is enabled on the system i.e., the value of 'ccmPeriodicSwInventoryMsgEnable' object is set to 'true'. The input should be in HH:MM format ranging from 00:00 to 23:59.")
_CcmAlertRateLimit_Type = Unsigned32
_CcmAlertRateLimit_Object = MibScalar
ccmAlertRateLimit = _CcmAlertRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 34),
    _CcmAlertRateLimit_Type()
)
ccmAlertRateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmAlertRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    ccmAlertRateLimit.setUnits("alerts per minute")
if mibBuilder.loadTexts:
    ccmAlertRateLimit.setDescription("The rate-limit, in alerts per minute, of call home alerts generated by the system. Upon exceeding the rate, the alert is dropped.")
_CcmHttpProxyServerAddrType_Type = InetAddressType
_CcmHttpProxyServerAddrType_Object = MibScalar
ccmHttpProxyServerAddrType = _CcmHttpProxyServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 35),
    _CcmHttpProxyServerAddrType_Type()
)
ccmHttpProxyServerAddrType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmHttpProxyServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ccmHttpProxyServerAddrType.setDescription("This object specifies the type of the HTTP proxy server as represented by the value 'ccmHttpProxyServerAddr'.")
_CcmHttpProxyServerAddr_Type = InetAddress
_CcmHttpProxyServerAddr_Object = MibScalar
ccmHttpProxyServerAddr = _CcmHttpProxyServerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 36),
    _CcmHttpProxyServerAddr_Type()
)
ccmHttpProxyServerAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmHttpProxyServerAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccmHttpProxyServerAddr.setDescription("This object specifies the address of the HTTP proxy server. The type of this address is indicated by the value of 'ccmHttpProxyServerAddrType'.")


class _CcmHttpProxyServerPort_Type(Unsigned32):
    """Custom type ccmHttpProxyServerPort based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CcmHttpProxyServerPort_Type.__name__ = "Unsigned32"
_CcmHttpProxyServerPort_Object = MibScalar
ccmHttpProxyServerPort = _CcmHttpProxyServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 37),
    _CcmHttpProxyServerPort_Type()
)
ccmHttpProxyServerPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmHttpProxyServerPort.setStatus("current")
if mibBuilder.loadTexts:
    ccmHttpProxyServerPort.setDescription("This object specifies the port of the HTTP proxy server.")
_CcmHttpProxyServerUseEnable_Type = TruthValue
_CcmHttpProxyServerUseEnable_Object = MibScalar
ccmHttpProxyServerUseEnable = _CcmHttpProxyServerUseEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 38),
    _CcmHttpProxyServerUseEnable_Type()
)
ccmHttpProxyServerUseEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmHttpProxyServerUseEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmHttpProxyServerUseEnable.setDescription("This object enables/disables the use of HTTP proxy server configured for sending callhome messages over HTTP. A value of 'true' specifies that proxy server will be used. A value of 'false' specifies that the proxy server will not be used.")


class _CallHomeSmtpServerUseVrf_Type(CiscoVrfName):
    """Custom type callHomeSmtpServerUseVrf based on CiscoVrfName"""
    defaultValue = OctetString("default")


_CallHomeSmtpServerUseVrf_Type.__name__ = "CiscoVrfName"
_CallHomeSmtpServerUseVrf_Object = MibScalar
callHomeSmtpServerUseVrf = _CallHomeSmtpServerUseVrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 39),
    _CallHomeSmtpServerUseVrf_Type()
)
callHomeSmtpServerUseVrf.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeSmtpServerUseVrf.setStatus("current")
if mibBuilder.loadTexts:
    callHomeSmtpServerUseVrf.setDescription("The Virtual Routing and Forwarding (VRF) domain configured for this SMTP server. A zero length string indicates that there is no VRF domain configured and the default VRF domain is used A 'set' operation with zero length string indicates that there is no VRF domain configured. A subsequent 'get' operation on this object will return 'default'")


class _CcmHttpTransportUseVrf_Type(CiscoVrfName):
    """Custom type ccmHttpTransportUseVrf based on CiscoVrfName"""
    defaultValue = OctetString("default")


_CcmHttpTransportUseVrf_Type.__name__ = "CiscoVrfName"
_CcmHttpTransportUseVrf_Object = MibScalar
ccmHttpTransportUseVrf = _CcmHttpTransportUseVrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 40),
    _CcmHttpTransportUseVrf_Type()
)
ccmHttpTransportUseVrf.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmHttpTransportUseVrf.setStatus("current")
if mibBuilder.loadTexts:
    ccmHttpTransportUseVrf.setDescription("The Virtual Routing and Forwarding (VRF) domain configured for HTTP transport in Call Home. A zero length string indicates that there is no VRF domain configured and the default VRF domain is used A 'set' operation with zero length string indicates that there is no VRF domain configured. A subsequent 'get' operation on this object will return 'default'")
_CallHomeDataPrivacy_Type = CallHomeDataPrivacyLevel
_CallHomeDataPrivacy_Object = MibScalar
callHomeDataPrivacy = _CallHomeDataPrivacy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 1, 41),
    _CallHomeDataPrivacy_Type()
)
callHomeDataPrivacy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    callHomeDataPrivacy.setStatus("current")
if mibBuilder.loadTexts:
    callHomeDataPrivacy.setDescription("The objects specifies the privacy level of Call Home messages.")
_CcmCallHomeStats_ObjectIdentity = ObjectIdentity
ccmCallHomeStats = _CcmCallHomeStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2)
)
_CallHomeLastAlertSent_Type = TimeStamp
_CallHomeLastAlertSent_Object = MibScalar
callHomeLastAlertSent = _CallHomeLastAlertSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 1),
    _CallHomeLastAlertSent_Type()
)
callHomeLastAlertSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    callHomeLastAlertSent.setStatus("current")
if mibBuilder.loadTexts:
    callHomeLastAlertSent.setDescription("The value of sysUpTime when the last Call Home alert was sent.")
_CallHomeAlerts_Type = Counter32
_CallHomeAlerts_Object = MibScalar
callHomeAlerts = _CallHomeAlerts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 2),
    _CallHomeAlerts_Type()
)
callHomeAlerts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    callHomeAlerts.setStatus("current")
if mibBuilder.loadTexts:
    callHomeAlerts.setDescription("The number of Call Home alerts sent.")
_CallHomeHCAlerts_Type = Counter64
_CallHomeHCAlerts_Object = MibScalar
callHomeHCAlerts = _CallHomeHCAlerts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 3),
    _CallHomeHCAlerts_Type()
)
callHomeHCAlerts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    callHomeHCAlerts.setStatus("current")
if mibBuilder.loadTexts:
    callHomeHCAlerts.setDescription("The number of Call Home alerts sent. This object is a 64-bit version of callHomeAlerts")
_CcmAlertsDropped_Type = Counter64
_CcmAlertsDropped_Object = MibScalar
ccmAlertsDropped = _CcmAlertsDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 4),
    _CcmAlertsDropped_Type()
)
ccmAlertsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmAlertsDropped.setStatus("current")
if mibBuilder.loadTexts:
    ccmAlertsDropped.setDescription("The number of Call Home alerts dropped due to rate limiting configured through ccmAlertRateLimit.")
_CcmEventStatsTable_Object = MibTable
ccmEventStatsTable = _CcmEventStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 5)
)
if mibBuilder.loadTexts:
    ccmEventStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventStatsTable.setDescription("This table contains a list of Call Home message type for each Call Home event. An entry will exist for each call-home message type which supports Call Home event statistics.")
_CcmEventStatsEntry_Object = MibTableRow
ccmEventStatsEntry = _CcmEventStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 5, 1)
)
ccmEventStatsEntry.setIndexNames(
    (0, "CISCO-CALLHOME-MIB", "ccmEventStatsTypeIndex"),
    (0, "CISCO-CALLHOME-MIB", "ccmEventStatsMsgTypeIndex"),
)
if mibBuilder.loadTexts:
    ccmEventStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventStatsEntry.setDescription("An entry containing Call Home event statistics for a particular Call Home message type.")


class _CcmEventStatsTypeIndex_Type(Integer32):
    """Custom type ccmEventStatsTypeIndex based on Integer32"""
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
        *(("successful", 1),
          ("inQueue", 2),
          ("dropped", 3),
          ("failed", 4))
    )


_CcmEventStatsTypeIndex_Type.__name__ = "Integer32"
_CcmEventStatsTypeIndex_Object = MibTableColumn
ccmEventStatsTypeIndex = _CcmEventStatsTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 5, 1, 1),
    _CcmEventStatsTypeIndex_Type()
)
ccmEventStatsTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmEventStatsTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventStatsTypeIndex.setDescription("This object indicates the type of Call Home event. 'successful' - Call Home messages were generated successfully for corresponding Call Home event. 'inQueue' - Call Home events are queued for processing. 'dropped' - Call Home events were dropped due to the Rate Limiting feature within Call Home component. 'failed' - Call Home events which failed to generate Call Home messages.")


class _CcmEventStatsMsgTypeIndex_Type(Integer32):
    """Custom type ccmEventStatsMsgTypeIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("total", 1),
          ("email", 2),
          ("http", 3))
    )


_CcmEventStatsMsgTypeIndex_Type.__name__ = "Integer32"
_CcmEventStatsMsgTypeIndex_Object = MibTableColumn
ccmEventStatsMsgTypeIndex = _CcmEventStatsMsgTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 5, 1, 2),
    _CcmEventStatsMsgTypeIndex_Type()
)
ccmEventStatsMsgTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmEventStatsMsgTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventStatsMsgTypeIndex.setDescription("This object indicates the type of Call Home message. 'total' - statistics based on all the message types. 'email' - statistics for Call Home messages which use e-mail transport. 'http' - statistics for Call Home messages which use http transport.")
_CcmEventStatsTotal_Type = Counter64
_CcmEventStatsTotal_Object = MibTableColumn
ccmEventStatsTotal = _CcmEventStatsTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 5, 1, 3),
    _CcmEventStatsTotal_Type()
)
ccmEventStatsTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmEventStatsTotal.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventStatsTotal.setDescription("Total number of Call Home events.")
_CcmEventStatsConfiguration_Type = Counter64
_CcmEventStatsConfiguration_Object = MibTableColumn
ccmEventStatsConfiguration = _CcmEventStatsConfiguration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 5, 1, 4),
    _CcmEventStatsConfiguration_Type()
)
ccmEventStatsConfiguration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmEventStatsConfiguration.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventStatsConfiguration.setDescription("The number of Configuration Call Home events.")
_CcmEventStatsDiagnostic_Type = Counter64
_CcmEventStatsDiagnostic_Object = MibTableColumn
ccmEventStatsDiagnostic = _CcmEventStatsDiagnostic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 5, 1, 5),
    _CcmEventStatsDiagnostic_Type()
)
ccmEventStatsDiagnostic.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmEventStatsDiagnostic.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventStatsDiagnostic.setDescription("The number of Diagnostic Call Home events.")
_CcmEventStatsEnvironment_Type = Counter64
_CcmEventStatsEnvironment_Object = MibTableColumn
ccmEventStatsEnvironment = _CcmEventStatsEnvironment_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 5, 1, 6),
    _CcmEventStatsEnvironment_Type()
)
ccmEventStatsEnvironment.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmEventStatsEnvironment.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventStatsEnvironment.setDescription("The number of Environment Call Home events.")
_CcmEventStatsInventory_Type = Counter64
_CcmEventStatsInventory_Object = MibTableColumn
ccmEventStatsInventory = _CcmEventStatsInventory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 5, 1, 7),
    _CcmEventStatsInventory_Type()
)
ccmEventStatsInventory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmEventStatsInventory.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventStatsInventory.setDescription("The number of Inventory Call Home events.")
_CcmEventStatsSystemLog_Type = Counter64
_CcmEventStatsSystemLog_Object = MibTableColumn
ccmEventStatsSystemLog = _CcmEventStatsSystemLog_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 5, 1, 8),
    _CcmEventStatsSystemLog_Type()
)
ccmEventStatsSystemLog.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmEventStatsSystemLog.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventStatsSystemLog.setDescription("The number of System Log Call Home events.")
_CcmEventStatsTest_Type = Counter64
_CcmEventStatsTest_Object = MibTableColumn
ccmEventStatsTest = _CcmEventStatsTest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 5, 1, 9),
    _CcmEventStatsTest_Type()
)
ccmEventStatsTest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmEventStatsTest.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventStatsTest.setDescription("The number of Test Call Home events.")
_CcmEventStatsRequest_Type = Counter64
_CcmEventStatsRequest_Object = MibTableColumn
ccmEventStatsRequest = _CcmEventStatsRequest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 5, 1, 10),
    _CcmEventStatsRequest_Type()
)
ccmEventStatsRequest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmEventStatsRequest.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventStatsRequest.setDescription("The number of Request Call Home events.")
_CcmEventStatsSendCliOutput_Type = Counter64
_CcmEventStatsSendCliOutput_Object = MibTableColumn
ccmEventStatsSendCliOutput = _CcmEventStatsSendCliOutput_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 2, 5, 1, 11),
    _CcmEventStatsSendCliOutput_Type()
)
ccmEventStatsSendCliOutput.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmEventStatsSendCliOutput.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventStatsSendCliOutput.setDescription("The number of Send-CLI-Output Call Home events.")
_CcmCallHomeStatus_ObjectIdentity = ObjectIdentity
ccmCallHomeStatus = _CcmCallHomeStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 3)
)
_CcmSmtpServerStatusTimeStamp_Type = TimeStamp
_CcmSmtpServerStatusTimeStamp_Object = MibScalar
ccmSmtpServerStatusTimeStamp = _CcmSmtpServerStatusTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 3, 1),
    _CcmSmtpServerStatusTimeStamp_Type()
)
ccmSmtpServerStatusTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSmtpServerStatusTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServerStatusTimeStamp.setDescription("This object indicates the time when ccmSmtpServerStatusTable was last updated, either by a SNMP Servers check by ccmSmtpServerStatusInitiate or by a change in the SMTP servers configured in ccmSmtpServersTable.")
_CcmSmtpServerStatusInitiate_Type = TruthValue
_CcmSmtpServerStatusInitiate_Object = MibScalar
ccmSmtpServerStatusInitiate = _CcmSmtpServerStatusInitiate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 3, 2),
    _CcmSmtpServerStatusInitiate_Type()
)
ccmSmtpServerStatusInitiate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmSmtpServerStatusInitiate.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServerStatusInitiate.setDescription("A control object used to initiate the availability status check of the SMTP Servers configured in ccmSmtpServersTable. Setting this object to 'true' will check the status of the SMTP servers and update the status in ccmSmtpServerStatusTable. This object cannot be set to 'true' when the value of ccmSmtpServerStatusResult is 'inprogress'. Setting this object to 'false' has no effect. When read, this object always returns 'false'.")


class _CcmSmtpServerStatusResult_Type(Integer32):
    """Custom type ccmSmtpServerStatusResult based on Integer32"""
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
        *(("unknown", 1),
          ("successful", 2),
          ("inprogress", 3),
          ("failed", 4),
          ("noSmtpServerConfigured", 5))
    )


_CcmSmtpServerStatusResult_Type.__name__ = "Integer32"
_CcmSmtpServerStatusResult_Object = MibScalar
ccmSmtpServerStatusResult = _CcmSmtpServerStatusResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 3, 3),
    _CcmSmtpServerStatusResult_Type()
)
ccmSmtpServerStatusResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSmtpServerStatusResult.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServerStatusResult.setDescription("This object provides the status of the last SMTP status check initiated by ccmSmtpServerStatusInitiate. Management stations could read value of this object after a successful set of the ccmSmtpServerStatusInitiate object to find out the result of the SMTP server status check.")
_CcmSmtpServerStatusTable_Object = MibTable
ccmSmtpServerStatusTable = _CcmSmtpServerStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 3, 4)
)
if mibBuilder.loadTexts:
    ccmSmtpServerStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServerStatusTable.setDescription("A list of SMTP servers. An entry will exist for each SMTP server which is configured in the ccmSmtpServersTable if the value of ccmSmtpServerStatusResult is 'successful'.")
_CcmSmtpServerStatusEntry_Object = MibTableRow
ccmSmtpServerStatusEntry = _CcmSmtpServerStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 3, 4, 1)
)
ccmSmtpServerStatusEntry.setIndexNames(
    (0, "CISCO-CALLHOME-MIB", "ccmSmtpServersAddrType"),
    (0, "CISCO-CALLHOME-MIB", "ccmSmtpServersAddr"),
)
if mibBuilder.loadTexts:
    ccmSmtpServerStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServerStatusEntry.setDescription("An entry containing availability status of a particular SMTP Server.")


class _CcmSmtpServerStatusAvailability_Type(Integer32):
    """Custom type ccmSmtpServerStatusAvailability based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("available", 1),
          ("notAvailable", 2),
          ("unknown", 3))
    )


_CcmSmtpServerStatusAvailability_Type.__name__ = "Integer32"
_CcmSmtpServerStatusAvailability_Object = MibTableColumn
ccmSmtpServerStatusAvailability = _CcmSmtpServerStatusAvailability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 3, 4, 1, 1),
    _CcmSmtpServerStatusAvailability_Type()
)
ccmSmtpServerStatusAvailability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmSmtpServerStatusAvailability.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServerStatusAvailability.setDescription("This variable indicates whether the SMTP Server is currently available.")
_CcmOnDemandMsgServAvailable_Type = TruthValue
_CcmOnDemandMsgServAvailable_Object = MibScalar
ccmOnDemandMsgServAvailable = _CcmOnDemandMsgServAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 3, 5),
    _CcmOnDemandMsgServAvailable_Type()
)
ccmOnDemandMsgServAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmOnDemandMsgServAvailable.setStatus("current")
if mibBuilder.loadTexts:
    ccmOnDemandMsgServAvailable.setDescription("This object indicates whether the system is ready to generate on demand Call Home messages. A value of 'true' indicates that the system is ready to generate on demand Call Home messages. A value of 'false' indicates that sending of on demand Call Home messages can not be initiated.")
_CcmCallHomeOnDemandActions_ObjectIdentity = ObjectIdentity
ccmCallHomeOnDemandActions = _CcmCallHomeOnDemandActions_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 4)
)
_CcmOnDemandMsgSendControl_ObjectIdentity = ObjectIdentity
ccmOnDemandMsgSendControl = _CcmOnDemandMsgSendControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 4, 1)
)


class _CcmOnDemandMsgSendAlertGroup_Type(Unsigned32):
    """Custom type ccmOnDemandMsgSendAlertGroup based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 256),
    )


_CcmOnDemandMsgSendAlertGroup_Type.__name__ = "Unsigned32"
_CcmOnDemandMsgSendAlertGroup_Object = MibScalar
ccmOnDemandMsgSendAlertGroup = _CcmOnDemandMsgSendAlertGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 4, 1, 1),
    _CcmOnDemandMsgSendAlertGroup_Type()
)
ccmOnDemandMsgSendAlertGroup.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmOnDemandMsgSendAlertGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmOnDemandMsgSendAlertGroup.setDescription("The object specifies the alert group for which on demand Call Home message should be generated. Only those alert groups whose corresponding instance of callHomeAlertGroupCapability has 'onDemand' or 'onDemandPerEntity', may be set for this object. Value of this object should be ignored if the value of ccmOnDemandMessageType is other than 'alertGroup'.")


class _CcmOnDemandMsgSendProfile_Type(SnmpAdminString):
    """Custom type ccmOnDemandMsgSendProfile based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 31),
    )


_CcmOnDemandMsgSendProfile_Type.__name__ = "SnmpAdminString"
_CcmOnDemandMsgSendProfile_Object = MibScalar
ccmOnDemandMsgSendProfile = _CcmOnDemandMsgSendProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 4, 1, 2),
    _CcmOnDemandMsgSendProfile_Type()
)
ccmOnDemandMsgSendProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmOnDemandMsgSendProfile.setStatus("current")
if mibBuilder.loadTexts:
    ccmOnDemandMsgSendProfile.setDescription("This object specifies the name of the profile for which the on demand Call Home messages should be generated. A zero length string for this object indicates that on demand Call Home messages are generated for all profiles. Value of this object should be ignored if the value of ccmOnDemandMessageType is other than 'alertGroup'.")
_CcmOnDemandMsgSendEntPhyIndex_Type = EntPhysicalIndexOrZero
_CcmOnDemandMsgSendEntPhyIndex_Object = MibScalar
ccmOnDemandMsgSendEntPhyIndex = _CcmOnDemandMsgSendEntPhyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 4, 1, 3),
    _CcmOnDemandMsgSendEntPhyIndex_Type()
)
ccmOnDemandMsgSendEntPhyIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmOnDemandMsgSendEntPhyIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccmOnDemandMsgSendEntPhyIndex.setDescription("This object specifies the value of entPhysicalIndex of the physical entity for which the on demand Call Home messages should be generated. Only those entities which support generation of on demand Call Home messages may be specified for this object. The value of this object should be ignored if alert group specified by ccmOnDemandMsgSendAlertGroup does not have 'onDemandPerEntity' capability. Value of this object should be ignored if the value of ccmOnDemandMessageType is other than 'alertGroup'.")
_CcmOnDemandMsgSendTrigger_Type = TruthValue
_CcmOnDemandMsgSendTrigger_Object = MibScalar
ccmOnDemandMsgSendTrigger = _CcmOnDemandMsgSendTrigger_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 4, 1, 4),
    _CcmOnDemandMsgSendTrigger_Type()
)
ccmOnDemandMsgSendTrigger.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmOnDemandMsgSendTrigger.setStatus("current")
if mibBuilder.loadTexts:
    ccmOnDemandMsgSendTrigger.setDescription("Object to trigger on demand Call Home messages. Setting the object to 'true' triggers on demand Call Home messages. Setting the object to 'false' has no effect. When read, this object always returns 'false'.")
_CcmOnDemandCliMsgControl_ObjectIdentity = ObjectIdentity
ccmOnDemandCliMsgControl = _CcmOnDemandCliMsgControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 4, 2)
)
_CcmOnDemandCliMsgCliList_Type = SnmpAdminString
_CcmOnDemandCliMsgCliList_Object = MibScalar
ccmOnDemandCliMsgCliList = _CcmOnDemandCliMsgCliList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 4, 2, 1),
    _CcmOnDemandCliMsgCliList_Type()
)
ccmOnDemandCliMsgCliList.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmOnDemandCliMsgCliList.setStatus("current")
if mibBuilder.loadTexts:
    ccmOnDemandCliMsgCliList.setDescription("The object specifies a list of commands that will be executed and the output of which will be part of on demand Call Home message. The list contains one or more commands which are separated by ';'. Examples of command list: - show version - show version;show module;show vlan")


class _CcmOnDemandCliMsgTransport_Type(Integer32):
    """Custom type ccmOnDemandCliMsgTransport based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("email", 1),
          ("http", 2))
    )


_CcmOnDemandCliMsgTransport_Type.__name__ = "Integer32"
_CcmOnDemandCliMsgTransport_Object = MibScalar
ccmOnDemandCliMsgTransport = _CcmOnDemandCliMsgTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 4, 2, 2),
    _CcmOnDemandCliMsgTransport_Type()
)
ccmOnDemandCliMsgTransport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmOnDemandCliMsgTransport.setStatus("current")
if mibBuilder.loadTexts:
    ccmOnDemandCliMsgTransport.setDescription("The object specifies the transport method used to deliver the on demand Call Home messages with CLI output. 'email' -- Indicates that on demand message will be delivered via e-mail. 'http' -- Indicates that on demand message will be delivered via HTTP.")
_CcmOnDemandCliMsgEmail_Type = SnmpAdminString
_CcmOnDemandCliMsgEmail_Object = MibScalar
ccmOnDemandCliMsgEmail = _CcmOnDemandCliMsgEmail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 4, 2, 3),
    _CcmOnDemandCliMsgEmail_Type()
)
ccmOnDemandCliMsgEmail.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmOnDemandCliMsgEmail.setStatus("current")
if mibBuilder.loadTexts:
    ccmOnDemandCliMsgEmail.setDescription("The object specifies the e-mail address to which the on demand Call Home message with CLI output will be sent if ccmOnDemandCliMsgTransport is 'email'. The object specifies the e-mail address to which the Smart Call Home backend will forward the on demand Call Home message with CLI output if ccmOnDemandCliMsgTransport is 'http'.")
_CcmOnDemandCliMsgFormat_Type = CallHomeMsgFormat
_CcmOnDemandCliMsgFormat_Object = MibScalar
ccmOnDemandCliMsgFormat = _CcmOnDemandCliMsgFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 4, 2, 4),
    _CcmOnDemandCliMsgFormat_Type()
)
ccmOnDemandCliMsgFormat.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmOnDemandCliMsgFormat.setStatus("current")
if mibBuilder.loadTexts:
    ccmOnDemandCliMsgFormat.setDescription("This object specifies the format of the on demand Call Home message with CLI output.")
_CcmOnDemandCliMsgTacServiceReqId_Type = SnmpAdminString
_CcmOnDemandCliMsgTacServiceReqId_Object = MibScalar
ccmOnDemandCliMsgTacServiceReqId = _CcmOnDemandCliMsgTacServiceReqId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 4, 2, 5),
    _CcmOnDemandCliMsgTacServiceReqId_Type()
)
ccmOnDemandCliMsgTacServiceReqId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmOnDemandCliMsgTacServiceReqId.setStatus("current")
if mibBuilder.loadTexts:
    ccmOnDemandCliMsgTacServiceReqId.setDescription("This object specifies the Service Request Identifier associated with on demand Call Home message with CLI output.")
_CcmOnDemandCliMsgTrigger_Type = TruthValue
_CcmOnDemandCliMsgTrigger_Object = MibScalar
ccmOnDemandCliMsgTrigger = _CcmOnDemandCliMsgTrigger_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 4, 2, 6),
    _CcmOnDemandCliMsgTrigger_Type()
)
ccmOnDemandCliMsgTrigger.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmOnDemandCliMsgTrigger.setStatus("current")
if mibBuilder.loadTexts:
    ccmOnDemandCliMsgTrigger.setDescription("Object to trigger on demand Call Home messages with CLI output. Setting the object to 'true' triggers on demand Call Home messages. Setting the object to 'false' has no effect. When read, this object always returns 'false'.")
_CcmSmartCallHomeActions_ObjectIdentity = ObjectIdentity
ccmSmartCallHomeActions = _CcmSmartCallHomeActions_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 5)
)


class _CcmSmartCallHomeProfile_Type(SnmpAdminString):
    """Custom type ccmSmartCallHomeProfile based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 31),
    )


_CcmSmartCallHomeProfile_Type.__name__ = "SnmpAdminString"
_CcmSmartCallHomeProfile_Object = MibScalar
ccmSmartCallHomeProfile = _CcmSmartCallHomeProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 5, 1),
    _CcmSmartCallHomeProfile_Type()
)
ccmSmartCallHomeProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmSmartCallHomeProfile.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmartCallHomeProfile.setDescription("This object specifies the name of the profile for which the Smart Call Home messages should be generated. A zero length string for this object indicates that the Smart Call Home messages are generated only for Cisco-TAC profile.")


class _CcmSmartCallHomeServiceType_Type(Integer32):
    """Custom type ccmSmartCallHomeServiceType based on Integer32"""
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
        *(("commandReference", 1),
          ("configSanity", 2),
          ("bugsList", 3),
          ("outputAnalysis", 4),
          ("productAdvisory", 5))
    )


_CcmSmartCallHomeServiceType_Type.__name__ = "Integer32"
_CcmSmartCallHomeServiceType_Object = MibScalar
ccmSmartCallHomeServiceType = _CcmSmartCallHomeServiceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 5, 2),
    _CcmSmartCallHomeServiceType_Type()
)
ccmSmartCallHomeServiceType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmSmartCallHomeServiceType.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmartCallHomeServiceType.setDescription("The object specifies the type of service requested from Smart Call Home server. 'commandReference' indicates a request for command reference to Smart Call Home server. 'configSanity' indicates a request for config-sanity request to Smart Call Home server. 'bugsList' indicates a request for bugs-list to Smart Call Home server. 'outputAnalysis' indicates a request for output-analysis to Smart Call Home server. 'productAdvisory' indicates a request for exceptions report/advisory to Smart Call Home server.")
_CcmSmartCallHomeAnalysisCmd_Type = SnmpAdminString
_CcmSmartCallHomeAnalysisCmd_Object = MibScalar
ccmSmartCallHomeAnalysisCmd = _CcmSmartCallHomeAnalysisCmd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 5, 3),
    _CcmSmartCallHomeAnalysisCmd_Type()
)
ccmSmartCallHomeAnalysisCmd.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmSmartCallHomeAnalysisCmd.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmartCallHomeAnalysisCmd.setDescription("The object specifies an existing display/show command on the the system. The output of the command will be included in the Call Home message and be processed by Cisco backend OI (Output Interpreter) tool for further analysis. This object is applicable only if the value of the corresponding ccmSmartCallHomeServiceType is 'outputAnalysis'.")
_CcmSmartCallHomeCcoId_Type = SnmpAdminString
_CcmSmartCallHomeCcoId_Object = MibScalar
ccmSmartCallHomeCcoId = _CcmSmartCallHomeCcoId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 5, 4),
    _CcmSmartCallHomeCcoId_Type()
)
ccmSmartCallHomeCcoId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmSmartCallHomeCcoId.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmartCallHomeCcoId.setDescription("The object specifies registered CCO ID (Cisco Connection Online) ID to which the response to Smart Call Home requests should be directed. Response from Cisco will be directed to system contact address specified in the Smart Call Home request if value of this object is a zero length string.")
_CcmSmartCallHomeTrigger_Type = TruthValue
_CcmSmartCallHomeTrigger_Object = MibScalar
ccmSmartCallHomeTrigger = _CcmSmartCallHomeTrigger_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 5, 5),
    _CcmSmartCallHomeTrigger_Type()
)
ccmSmartCallHomeTrigger.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmSmartCallHomeTrigger.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmartCallHomeTrigger.setDescription("Object to trigger Smart Call Home request messages. Setting the object to 'true' triggers Smart Call Home request message. The object can be set to the value of 'true' only if ccmOnDemandMsgServAvailable returns 'true'. Setting the object to 'false' has no effect. When read, this object always returns 'false'.")
_CcmCallHomeVrf_ObjectIdentity = ObjectIdentity
ccmCallHomeVrf = _CcmCallHomeVrf_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 6)
)
_CcmCallHomeVrfName_Type = CiscoVrfName
_CcmCallHomeVrfName_Object = MibScalar
ccmCallHomeVrfName = _CcmCallHomeVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 6, 1),
    _CcmCallHomeVrfName_Type()
)
ccmCallHomeVrfName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmCallHomeVrfName.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeVrfName.setDescription("The name of Virtual Routing and Forwarding (VRF) domain configured for Call Home feature. A zero length string indicates that there is no VRF domain configured and the default VRF domain is used by Call Home feature.")
_CcmCallHomeMessageSource_ObjectIdentity = ObjectIdentity
ccmCallHomeMessageSource = _CcmCallHomeMessageSource_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 7)
)
_CcmMsgSourceIpAddrType_Type = InetAddressType
_CcmMsgSourceIpAddrType_Object = MibScalar
ccmMsgSourceIpAddrType = _CcmMsgSourceIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 7, 1),
    _CcmMsgSourceIpAddrType_Type()
)
ccmMsgSourceIpAddrType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmMsgSourceIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ccmMsgSourceIpAddrType.setDescription("The type of Internet address to be used as the source address while generating Call Home messages. Changing the value of this object may change the value of ccmMsgSourceInterface.")
_CcmMsgSourceIpAddr_Type = InetAddress
_CcmMsgSourceIpAddr_Object = MibScalar
ccmMsgSourceIpAddr = _CcmMsgSourceIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 7, 2),
    _CcmMsgSourceIpAddr_Type()
)
ccmMsgSourceIpAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmMsgSourceIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    ccmMsgSourceIpAddr.setDescription("The Internet address to be used as the source address while generating Call Home messages. The type of this address is determined by the ccmMessageSourceIpAddrType object.")
_CcmMsgSourceInterface_Type = InterfaceIndexOrZero
_CcmMsgSourceInterface_Object = MibScalar
ccmMsgSourceInterface = _CcmMsgSourceInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 7, 3),
    _CcmMsgSourceInterface_Type()
)
ccmMsgSourceInterface.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmMsgSourceInterface.setStatus("current")
if mibBuilder.loadTexts:
    ccmMsgSourceInterface.setDescription("The interface to be used while generating Call Home messages. A value of zero indicates that a source interface is not specified. Changing the value of this object may change the value of ccmMsgSourceIpAddrType and ccmMsgSourceIpAddr.")
_CcmCallhomeEvents_ObjectIdentity = ObjectIdentity
ccmCallhomeEvents = _CcmCallhomeEvents_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 8)
)
_CcmEventDescription_Type = SnmpAdminString
_CcmEventDescription_Object = MibScalar
ccmEventDescription = _CcmEventDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 8, 1),
    _CcmEventDescription_Type()
)
ccmEventDescription.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmEventDescription.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventDescription.setDescription("This object indicates the description of the Call Home event that occurred in the system.")
_CcmEventTime_Type = TimeStamp
_CcmEventTime_Object = MibScalar
ccmEventTime = _CcmEventTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 8, 2),
    _CcmEventTime_Type()
)
ccmEventTime.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmEventTime.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventTime.setDescription("This object indicates Time when the last Call Home alert was triggered.")
_CcmEventUrgencyLevel_Type = CallHomeMsgLevel
_CcmEventUrgencyLevel_Object = MibScalar
ccmEventUrgencyLevel = _CcmEventUrgencyLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 8, 3),
    _CcmEventUrgencyLevel_Type()
)
ccmEventUrgencyLevel.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccmEventUrgencyLevel.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventUrgencyLevel.setDescription("This object specifies the minimum urgency level, associated with Call Home event that occurred in the system.")
_CcmCallHomeDiagSignature_ObjectIdentity = ObjectIdentity
ccmCallHomeDiagSignature = _CcmCallHomeDiagSignature_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 9)
)
_CcmDiagSignatureActive_Type = TruthValue
_CcmDiagSignatureActive_Object = MibScalar
ccmDiagSignatureActive = _CcmDiagSignatureActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 9, 1),
    _CcmDiagSignatureActive_Type()
)
ccmDiagSignatureActive.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmDiagSignatureActive.setStatus("current")
if mibBuilder.loadTexts:
    ccmDiagSignatureActive.setDescription("The object specifies if the Diagnostic Signature functionality of Call Home is active. Diagnostic signatures allow customers to download Cisco digitally signed signatures to devices, and call home will be able to support new events and new actions without upgrading the software. A value of 'true' makes the Diagnostic Signature functionality active.")


class _CcmDiagSignatureProfileName_Type(SnmpAdminString):
    """Custom type ccmDiagSignatureProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 31),
    )


_CcmDiagSignatureProfileName_Type.__name__ = "SnmpAdminString"
_CcmDiagSignatureProfileName_Object = MibScalar
ccmDiagSignatureProfileName = _CcmDiagSignatureProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 9, 2),
    _CcmDiagSignatureProfileName_Type()
)
ccmDiagSignatureProfileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmDiagSignatureProfileName.setStatus("current")
if mibBuilder.loadTexts:
    ccmDiagSignatureProfileName.setDescription("This object specifies the profile that will use the Diagnostic Signature functionality. A zero length string for this object indicates that Cisco-TAC profile will use the Diagnostic Signature functionality.")
_CcmCallHomeDiagSignatureInfoTable_Object = MibTable
ccmCallHomeDiagSignatureInfoTable = _CcmCallHomeDiagSignatureInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 9, 3)
)
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureInfoTable.setDescription("A list of Call Home Diagnostic Signatures installed on the device.")
_CcmCallHomeDiagSignatureInfoEntry_Object = MibTableRow
ccmCallHomeDiagSignatureInfoEntry = _CcmCallHomeDiagSignatureInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 9, 3, 1)
)
ccmCallHomeDiagSignatureInfoEntry.setIndexNames(
    (1, "CISCO-CALLHOME-MIB", "ccmCallHomeDiagSignatureName"),
)
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureInfoEntry.setDescription("An entry containing management information of a Call Home Diagnostic Signature.")


class _CcmCallHomeDiagSignatureName_Type(SnmpAdminString):
    """Custom type ccmCallHomeDiagSignatureName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 31),
    )


_CcmCallHomeDiagSignatureName_Type.__name__ = "SnmpAdminString"
_CcmCallHomeDiagSignatureName_Object = MibTableColumn
ccmCallHomeDiagSignatureName = _CcmCallHomeDiagSignatureName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 9, 3, 1, 1),
    _CcmCallHomeDiagSignatureName_Type()
)
ccmCallHomeDiagSignatureName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureName.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureName.setDescription("The name of Call Home Diagnostic Signature installed on the device.")


class _CcmCallHomeDiagSignatureType_Type(Integer32):
    """Custom type ccmCallHomeDiagSignatureType based on Integer32"""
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
        *(("meta", 1),
          ("tcl", 2),
          ("applet", 3),
          ("mixed", 4))
    )


_CcmCallHomeDiagSignatureType_Type.__name__ = "Integer32"
_CcmCallHomeDiagSignatureType_Object = MibTableColumn
ccmCallHomeDiagSignatureType = _CcmCallHomeDiagSignatureType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 9, 3, 1, 2),
    _CcmCallHomeDiagSignatureType_Type()
)
ccmCallHomeDiagSignatureType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureType.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureType.setDescription("The type of this Call Home Diagnostic Signature.")
_CcmCallHomeDiagSignatureFuncDescr_Type = SnmpAdminString
_CcmCallHomeDiagSignatureFuncDescr_Object = MibTableColumn
ccmCallHomeDiagSignatureFuncDescr = _CcmCallHomeDiagSignatureFuncDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 9, 3, 1, 3),
    _CcmCallHomeDiagSignatureFuncDescr_Type()
)
ccmCallHomeDiagSignatureFuncDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureFuncDescr.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureFuncDescr.setDescription("A user friendly string providing functionality description for this Call Home Diagnostic Signature.")
_CcmCallHomeDiagSignatureRev_Type = SnmpAdminString
_CcmCallHomeDiagSignatureRev_Object = MibTableColumn
ccmCallHomeDiagSignatureRev = _CcmCallHomeDiagSignatureRev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 9, 3, 1, 4),
    _CcmCallHomeDiagSignatureRev_Type()
)
ccmCallHomeDiagSignatureRev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureRev.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureRev.setDescription("The revision information of Call Home Diagnostic Signature.")


class _CcmCallHomeDiagSignatureSigner_Type(Integer32):
    """Custom type ccmCallHomeDiagSignatureSigner based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("cisco", 1),
          ("partner", 2),
          ("thirdParty", 3))
    )


_CcmCallHomeDiagSignatureSigner_Type.__name__ = "Integer32"
_CcmCallHomeDiagSignatureSigner_Object = MibTableColumn
ccmCallHomeDiagSignatureSigner = _CcmCallHomeDiagSignatureSigner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 9, 3, 1, 5),
    _CcmCallHomeDiagSignatureSigner_Type()
)
ccmCallHomeDiagSignatureSigner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureSigner.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureSigner.setDescription("The entity who signed this Call Home Diagnostic Signature. 'cisco' - Diagnostic Signature has been signed by Cisco. 'partner' - Diagnostic Signature has been signed by a Cisco partner. 'thirdParty' - Diagnostic Signature has been signed by a third-party.")
_CcmCallHomeDiagSignatureTriggerCount_Type = Counter32
_CcmCallHomeDiagSignatureTriggerCount_Object = MibTableColumn
ccmCallHomeDiagSignatureTriggerCount = _CcmCallHomeDiagSignatureTriggerCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 9, 3, 1, 6),
    _CcmCallHomeDiagSignatureTriggerCount_Type()
)
ccmCallHomeDiagSignatureTriggerCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureTriggerCount.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureTriggerCount.setDescription("The number of times this Call Home Diagnostic Signature has been triggered.")
_CcmCallHomeDiagSignatureAvgRuntime_Type = Unsigned32
_CcmCallHomeDiagSignatureAvgRuntime_Object = MibTableColumn
ccmCallHomeDiagSignatureAvgRuntime = _CcmCallHomeDiagSignatureAvgRuntime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 9, 3, 1, 7),
    _CcmCallHomeDiagSignatureAvgRuntime_Type()
)
ccmCallHomeDiagSignatureAvgRuntime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureAvgRuntime.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureAvgRuntime.setUnits("milli seconds")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureAvgRuntime.setDescription("The average run time of this Call Home Diagnostic Signature.")
_CcmCallHomeDiagSignatureMaxRuntime_Type = Unsigned32
_CcmCallHomeDiagSignatureMaxRuntime_Object = MibTableColumn
ccmCallHomeDiagSignatureMaxRuntime = _CcmCallHomeDiagSignatureMaxRuntime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 9, 3, 1, 8),
    _CcmCallHomeDiagSignatureMaxRuntime_Type()
)
ccmCallHomeDiagSignatureMaxRuntime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureMaxRuntime.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureMaxRuntime.setUnits("milli seconds")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureMaxRuntime.setDescription("The maximum amount of time it took to run this Call Home Diagnostic Signature.")
_CcmCallHomeSecurity_ObjectIdentity = ObjectIdentity
ccmCallHomeSecurity = _CcmCallHomeSecurity_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 10)
)


class _CcmCallHomeSecurityLevel_Type(Integer32):
    """Custom type ccmCallHomeSecurityLevel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("normal", 1),
          ("high", 2))
    )


_CcmCallHomeSecurityLevel_Type.__name__ = "Integer32"
_CcmCallHomeSecurityLevel_Object = MibScalar
ccmCallHomeSecurityLevel = _CcmCallHomeSecurityLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 10, 1),
    _CcmCallHomeSecurityLevel_Type()
)
ccmCallHomeSecurityLevel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmCallHomeSecurityLevel.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeSecurityLevel.setDescription("This object specifies the security level for Call Home. normal - running configuration and show CLI output are not changed within Call Home messages. high - system reveal subset of running configuration and show CLI output within Call Home messages due to privacy and security concern.")
_CcmCallHomeReporting_ObjectIdentity = ObjectIdentity
ccmCallHomeReporting = _CcmCallHomeReporting_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 11)
)
_CcmAnonymousReportingEnable_Type = TruthValue
_CcmAnonymousReportingEnable_Object = MibScalar
ccmAnonymousReportingEnable = _CcmAnonymousReportingEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 11, 1),
    _CcmAnonymousReportingEnable_Type()
)
ccmAnonymousReportingEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmAnonymousReportingEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmAnonymousReportingEnable.setDescription("This object specifies if anonymous reporting functionality is enable for Call Home. A value of 'true' enables the anonymous reporting functionality.")
_CcmCallHomeHttpProxy_ObjectIdentity = ObjectIdentity
ccmCallHomeHttpProxy = _CcmCallHomeHttpProxy_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 12)
)
_CcmCallHomeAaa_ObjectIdentity = ObjectIdentity
ccmCallHomeAaa = _CcmCallHomeAaa_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 13)
)
_CcmAaaAuthEnable_Type = TruthValue
_CcmAaaAuthEnable_Object = MibScalar
ccmAaaAuthEnable = _CcmAaaAuthEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 13, 1),
    _CcmAaaAuthEnable_Type()
)
ccmAaaAuthEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmAaaAuthEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccmAaaAuthEnable.setDescription("The object specifies if the AAA authorization is required when running the CLI commands in Call Home messages. A value of 'true' enables the AAA authorization for the CLI commands in Call Home messages.")
_CcmAaaAuthUserName_Type = SnmpAdminString
_CcmAaaAuthUserName_Object = MibScalar
ccmAaaAuthUserName = _CcmAaaAuthUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 1, 13, 2),
    _CcmAaaAuthUserName_Type()
)
ccmAaaAuthUserName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccmAaaAuthUserName.setStatus("current")
if mibBuilder.loadTexts:
    ccmAaaAuthUserName.setDescription("The object specifies the user name used by Call Home for AAA authorization. Value of this object should be ignored if ccmAaaAuthEnable is 'false'.")
_ChMIBConformance_ObjectIdentity = ObjectIdentity
chMIBConformance = _ChMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2)
)
_ChMIBCompliances_ObjectIdentity = ObjectIdentity
chMIBCompliances = _ChMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 1)
)
_ChMIBGroups_ObjectIdentity = ObjectIdentity
chMIBGroups = _ChMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2)
)

# Managed Objects groups

chSystemInformationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 1)
)
chSystemInformationGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "sysContactPhoneNumber"),
        ("CISCO-CALLHOME-MIB", "sysContactEmailAddress"),
        ("CISCO-CALLHOME-MIB", "sysStreetAddress"),
        ("CISCO-CALLHOME-MIB", "callHomeCustomerId"),
        ("CISCO-CALLHOME-MIB", "callHomeContractId"),
        ("CISCO-CALLHOME-MIB", "callHomeSiteId"),
        ("CISCO-CALLHOME-MIB", "callHomeDeviceServicePriority"))
)
if mibBuilder.loadTexts:
    chSystemInformationGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    chSystemInformationGroup.setDescription("A collection of objects for displaying and configuring system information pertaining to Call Home.")

chConfigurationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 2)
)
chConfigurationGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "callHomeEnable"),
        ("CISCO-CALLHOME-MIB", "callHomeAlertAction"),
        ("CISCO-CALLHOME-MIB", "callHomeAlertActionStatus"),
        ("CISCO-CALLHOME-MIB", "callHomeAlertActionFailureCause"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileMsgFormat"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileMaxMsgSize"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileTrnsprtMthd"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileStatus"),
        ("CISCO-CALLHOME-MIB", "callHomeEmailAddrTblMaxEntries"),
        ("CISCO-CALLHOME-MIB", "callHomeDestEmailAddress"),
        ("CISCO-CALLHOME-MIB", "callHomeDestEmailAddressStatus"),
        ("CISCO-CALLHOME-MIB", "callHomeEmailFrom"),
        ("CISCO-CALLHOME-MIB", "callHomeEmailReplyTo"))
)
if mibBuilder.loadTexts:
    chConfigurationGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    chConfigurationGroup.setDescription("A collection of objects for displaying and configuring Call Home parameters.")

chEmailMsgDispGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 3)
)
chEmailMsgDispGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "callHomeEmailMsgDispNotification")
)
if mibBuilder.loadTexts:
    chEmailMsgDispGroup.setStatus("current")
if mibBuilder.loadTexts:
    chEmailMsgDispGroup.setDescription("A collection of object(s) for displaying and configuring e-mail address to which the e-mail disposition notification should be sent.")

chSingleSmtpServerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 4)
)
chSingleSmtpServerGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "callHomeSmtpServerAddrType"),
        ("CISCO-CALLHOME-MIB", "callHomeSmtpServerAddr"),
        ("CISCO-CALLHOME-MIB", "callHomeSmtpServerPort"))
)
if mibBuilder.loadTexts:
    chSingleSmtpServerGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    chSingleSmtpServerGroup.setDescription("A collection of objects for displaying and configuring Call Home SMTP server on the devices which support only one SMTP server.")

chMultipleSmtpServersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 5)
)
chMultipleSmtpServersGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmSmtpServersTblMaxEntries"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServersPort"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServersStatus"))
)
if mibBuilder.loadTexts:
    chMultipleSmtpServersGroup.setStatus("current")
if mibBuilder.loadTexts:
    chMultipleSmtpServersGroup.setDescription("A collection of objects for displaying and configuring Call Home SMTP server on the devices which support on one SMTP server.")

chStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 6)
)
chStatisticsGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "callHomeLastAlertSent"),
        ("CISCO-CALLHOME-MIB", "callHomeAlerts"))
)
if mibBuilder.loadTexts:
    chStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    chStatisticsGroup.setDescription("A collection of objects for displaying Call Home statistics.")

ccmSysLogSeverityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 7)
)
ccmSysLogSeverityGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmSysLogSeverity")
)
if mibBuilder.loadTexts:
    ccmSysLogSeverityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmSysLogSeverityGroup.setDescription("A collection of object(s) for displaying and configuring Call Home syslog severity based on which Call Home alerts may be issued.")

ccmMIBNotificationsConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 8)
)
ccmMIBNotificationsConfigGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmEnableSmtpServerNotif")
)
if mibBuilder.loadTexts:
    ccmMIBNotificationsConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmMIBNotificationsConfigGroup.setDescription("A collection of objects for displaying and configuring Call Home notifications.")

chConfigurationGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 10)
)
chConfigurationGroup1.setObjects(
      *(("CISCO-CALLHOME-MIB", "callHomeEnable"),
        ("CISCO-CALLHOME-MIB", "callHomeAlertAction"),
        ("CISCO-CALLHOME-MIB", "callHomeAlertActionStatus"),
        ("CISCO-CALLHOME-MIB", "callHomeAlertActionFailureCause"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileMsgFormat"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileMaxMsgSize"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileTrnsprtMthd"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileStatus"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileMsgLevel"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileAlertGroups"),
        ("CISCO-CALLHOME-MIB", "callHomeEmailAddrTblMaxEntries"),
        ("CISCO-CALLHOME-MIB", "callHomeDestEmailAddress"),
        ("CISCO-CALLHOME-MIB", "callHomeDestEmailAddressStatus"),
        ("CISCO-CALLHOME-MIB", "callHomeEmailFrom"),
        ("CISCO-CALLHOME-MIB", "callHomeEmailReplyTo"),
        ("CISCO-CALLHOME-MIB", "callHomeAlertGroupName"))
)
if mibBuilder.loadTexts:
    chConfigurationGroup1.setStatus("deprecated")
if mibBuilder.loadTexts:
    chConfigurationGroup1.setDescription("A collection of objects for displaying and configuring Call Home parameters.")

chConfigurationGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 12)
)
chConfigurationGroup2.setObjects(
      *(("CISCO-CALLHOME-MIB", "callHomeEnable"),
        ("CISCO-CALLHOME-MIB", "callHomeAlertAction"),
        ("CISCO-CALLHOME-MIB", "callHomeAlertActionStatus"),
        ("CISCO-CALLHOME-MIB", "callHomeAlertActionFailureCause"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileMsgFormat"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileMaxMsgSize"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileTrnsprtMthd"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileStatus"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileMsgLevel"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileAlertGroups"),
        ("CISCO-CALLHOME-MIB", "callHomeEmailAddrTblMaxEntries"),
        ("CISCO-CALLHOME-MIB", "callHomeDestEmailAddress"),
        ("CISCO-CALLHOME-MIB", "callHomeDestEmailAddressStatus"),
        ("CISCO-CALLHOME-MIB", "callHomeEmailFrom"),
        ("CISCO-CALLHOME-MIB", "callHomeEmailReplyTo"),
        ("CISCO-CALLHOME-MIB", "callHomeAlertGroupName"),
        ("CISCO-CALLHOME-MIB", "ccmMsgThrottlingEnable"))
)
if mibBuilder.loadTexts:
    chConfigurationGroup2.setStatus("deprecated")
if mibBuilder.loadTexts:
    chConfigurationGroup2.setDescription("A collection of objects for displaying and configuring Call Home parameters.")

chSwInventoryInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 13)
)
chSwInventoryInfoGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "callHomeInventoryInfoName"),
        ("CISCO-CALLHOME-MIB", "callHomeInventoryInfoValue"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicSwInventoryMsgEnable"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicSwInventoryTimeFrame"))
)
if mibBuilder.loadTexts:
    chSwInventoryInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    chSwInventoryInfoGroup.setDescription("A collection of objects for displaying and configuring software inventory information.")

chPeriodicSwInventoryInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 14)
)
chPeriodicSwInventoryInfoGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmPeriodicSwInventoryMsgEnable"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicSwInventoryTimeFrame"))
)
if mibBuilder.loadTexts:
    chPeriodicSwInventoryInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    chPeriodicSwInventoryInfoGroup.setDescription("A collection of objects for configuring periodic software inventory information.")

chSwInventoryInfoGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 15)
)
chSwInventoryInfoGroup1.setObjects(
      *(("CISCO-CALLHOME-MIB", "callHomeInventoryInfoName"),
        ("CISCO-CALLHOME-MIB", "callHomeInventoryInfoValue"))
)
if mibBuilder.loadTexts:
    chSwInventoryInfoGroup1.setStatus("current")
if mibBuilder.loadTexts:
    chSwInventoryInfoGroup1.setDescription("A collection of objects for displaying software inventory information.")

ccmUserDefCmdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 16)
)
ccmUserDefCmdGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "callHomeUserDefMaxCmds"),
        ("CISCO-CALLHOME-MIB", "callHomeUserDefCmdName"),
        ("CISCO-CALLHOME-MIB", "callHomeUserDefCmdRowStatus"))
)
if mibBuilder.loadTexts:
    ccmUserDefCmdGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmUserDefCmdGroup.setDescription("A collection of objects for configuring user defined commands for the Call Home alert group types.")

ccmPeriodicSwInventoryInfoGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 17)
)
ccmPeriodicSwInventoryInfoGroup1.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmPeriodicSwInventoryTimeOfDay")
)
if mibBuilder.loadTexts:
    ccmPeriodicSwInventoryInfoGroup1.setStatus("current")
if mibBuilder.loadTexts:
    ccmPeriodicSwInventoryInfoGroup1.setDescription("A collection of objects for configuring the additional information of periodic software inventory information.")

ccmConfigurationGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 18)
)
ccmConfigurationGroup3.setObjects(
      *(("CISCO-CALLHOME-MIB", "callHomeEnable"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileMsgFormat"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileTrnsprtMthd"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileStatus"),
        ("CISCO-CALLHOME-MIB", "callHomeDestProfileMaxMsgSize"),
        ("CISCO-CALLHOME-MIB", "callHomeEmailAddrTblMaxEntries"),
        ("CISCO-CALLHOME-MIB", "callHomeDestEmailAddress"),
        ("CISCO-CALLHOME-MIB", "callHomeDestEmailAddressStatus"),
        ("CISCO-CALLHOME-MIB", "callHomeEmailFrom"),
        ("CISCO-CALLHOME-MIB", "callHomeEmailReplyTo"))
)
if mibBuilder.loadTexts:
    ccmConfigurationGroup3.setStatus("current")
if mibBuilder.loadTexts:
    ccmConfigurationGroup3.setDescription("A collection of objects for displaying and configuring Call Home parameters.")

ccmAlertActionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 19)
)
ccmAlertActionGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "callHomeAlertAction"),
        ("CISCO-CALLHOME-MIB", "callHomeAlertActionStatus"),
        ("CISCO-CALLHOME-MIB", "callHomeAlertActionFailureCause"))
)
if mibBuilder.loadTexts:
    ccmAlertActionGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmAlertActionGroup.setDescription("A collection of objects providing control and status information for Call Home alert actions.")

ccmProfileMessageLevelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 20)
)
ccmProfileMessageLevelGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "callHomeDestProfileMsgLevel")
)
if mibBuilder.loadTexts:
    ccmProfileMessageLevelGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmProfileMessageLevelGroup.setDescription("A collection of objects providing control over message filtering level for Call Home messages.")

ccmProfileActivationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 21)
)
ccmProfileActivationGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "callHomeDestProfileActive")
)
if mibBuilder.loadTexts:
    ccmProfileActivationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmProfileActivationGroup.setDescription("A collection of objects providing control over activating and deactivating configured Call Home profiles.")

ccmProfileTestGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 22)
)
ccmProfileTestGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmDestProfileTestTrigger"),
        ("CISCO-CALLHOME-MIB", "ccmDestProfileTestMessage"),
        ("CISCO-CALLHOME-MIB", "ccmDestProfileTestStatus"),
        ("CISCO-CALLHOME-MIB", "ccmDestProfileTestFailureCause"))
)
if mibBuilder.loadTexts:
    ccmProfileTestGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmProfileTestGroup.setDescription("A collection of objects providing control over generation of test alert messages for a profile.")

ccmProfileAlertGroupsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 23)
)
ccmProfileAlertGroupsGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "callHomeDestProfileAlertGroups"),
        ("CISCO-CALLHOME-MIB", "callHomeAlertGroupName"))
)
if mibBuilder.loadTexts:
    ccmProfileAlertGroupsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmProfileAlertGroupsGroup.setDescription("A collection of objects that provide names to identify alert-groups supported by the system and ability to associate them with various profiles.")

ccmProfileAlertGroupControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 24)
)
ccmProfileAlertGroupControlGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "callHomeAlertGroupEnable")
)
if mibBuilder.loadTexts:
    ccmProfileAlertGroupControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmProfileAlertGroupControlGroup.setDescription("A collection of objects providing control over enabling and disabling various alert-groups supported by the system.")

ccmThrottleConfigurationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 25)
)
ccmThrottleConfigurationGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmMsgThrottlingEnable")
)
if mibBuilder.loadTexts:
    ccmThrottleConfigurationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmThrottleConfigurationGroup.setDescription("A collection of objects for controlling Call Home message throttling functionality.")

ccmSmtpServersPriorityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 26)
)
ccmSmtpServersPriorityGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmSmtpServersPriority")
)
if mibBuilder.loadTexts:
    ccmSmtpServersPriorityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServersPriorityGroup.setDescription("A collection of object(s) providing priority related information for Call Home SMTP servers.")

ccmAlertGroupCapabilityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 27)
)
ccmAlertGroupCapabilityGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "callHomeAlertGroupCapability")
)
if mibBuilder.loadTexts:
    ccmAlertGroupCapabilityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmAlertGroupCapabilityGroup.setDescription("A collection of object(s) providing information about criteria used by system to issue message for the corresponding alert group.")

ccmHttpCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 28)
)
ccmHttpCfgGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "callHomeDestType"),
        ("CISCO-CALLHOME-MIB", "callHomeDestHttpUrl"))
)
if mibBuilder.loadTexts:
    ccmHttpCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmHttpCfgGroup.setDescription("A collection of object(s) for configuring HTTP transport related information for delivering Call Home messages.")

ccmSeverityAlertGroupCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 29)
)
ccmSeverityAlertGroupCfgGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmAlertGroupSeverity")
)
if mibBuilder.loadTexts:
    ccmSeverityAlertGroupCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmSeverityAlertGroupCfgGroup.setDescription("A collection of objects providing information of severity based alert groups.")

ccmPeriodicAlertGroupCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 30)
)
ccmPeriodicAlertGroupCfgGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmPeriodicAlertGroupInterval"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicAlertGroupDayOfWeek"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicAlertGroupDayOfMonth"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicAlertGroupHour"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicAlertGroupMinute"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicAlertGroupEnable"))
)
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmPeriodicAlertGroupCfgGroup.setDescription("A collection of objects providing information of periodic alert groups.")

ccmPatternAlertGroupCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 31)
)
ccmPatternAlertGroupCfgGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmMaxSyslogAlertGroupPatterns"),
        ("CISCO-CALLHOME-MIB", "ccmPatternAlertGroupSeverity"),
        ("CISCO-CALLHOME-MIB", "ccmPatternAlertGroupStorage"),
        ("CISCO-CALLHOME-MIB", "ccmPatternAlertGroupStatus"))
)
if mibBuilder.loadTexts:
    ccmPatternAlertGroupCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmPatternAlertGroupCfgGroup.setDescription("A collection of objects providing information of pattern based alert groups.")

ccmEventAlertGroupCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 32)
)
ccmEventAlertGroupCfgGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmEventAlertGroupEnable"),
        ("CISCO-CALLHOME-MIB", "ccmEventAlertGroupOperSeverity"))
)
if mibBuilder.loadTexts:
    ccmEventAlertGroupCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventAlertGroupCfgGroup.setDescription("A collection of objects providing information of event based alert groups.")

ccmSmtpMsgSendFailNotifCtrlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 33)
)
ccmSmtpMsgSendFailNotifCtrlGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifEnable")
)
if mibBuilder.loadTexts:
    ccmSmtpMsgSendFailNotifCtrlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpMsgSendFailNotifCtrlGroup.setDescription("A collection of object(s) to control SMTP message send failure related notification(s).")

ccmAlertHCStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 35)
)
ccmAlertHCStatisticsGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "callHomeHCAlerts")
)
if mibBuilder.loadTexts:
    ccmAlertHCStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmAlertHCStatisticsGroup.setDescription("A collection of objects for displaying Call Home 64 bit alert statistics.")

ccmAlertRateLimitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 36)
)
ccmAlertRateLimitGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmAlertsDropped"),
        ("CISCO-CALLHOME-MIB", "ccmAlertRateLimit"))
)
if mibBuilder.loadTexts:
    ccmAlertRateLimitGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmAlertRateLimitGroup.setDescription("A collection of object(s) providing information regarding the Call Home rate limit mechanism.")

ccmSmtpServerStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 37)
)
ccmSmtpServerStatusGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmSmtpServerStatusTimeStamp"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServerStatusInitiate"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServerStatusResult"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServerStatusAvailability"))
)
if mibBuilder.loadTexts:
    ccmSmtpServerStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServerStatusGroup.setDescription("A collection of object(s) providing information regarding status availability of Call Home Smtp Servers.")

ccmProfileHiMessageSizeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 38)
)
ccmProfileHiMessageSizeGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "callHomeDestProfileHiMaxMsgSize")
)
if mibBuilder.loadTexts:
    ccmProfileHiMessageSizeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmProfileHiMessageSizeGroup.setDescription("A collection of objects providing information regarding to maximum size message to destination.")

chSystemInformationGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 39)
)
chSystemInformationGroup1.setObjects(
      *(("CISCO-CALLHOME-MIB", "sysContactPhoneNumber"),
        ("CISCO-CALLHOME-MIB", "sysContactEmailAddress"),
        ("CISCO-CALLHOME-MIB", "sysStreetAddress"),
        ("CISCO-CALLHOME-MIB", "callHomeCustomerId"),
        ("CISCO-CALLHOME-MIB", "callHomeContractId"),
        ("CISCO-CALLHOME-MIB", "callHomeSiteId"))
)
if mibBuilder.loadTexts:
    chSystemInformationGroup1.setStatus("current")
if mibBuilder.loadTexts:
    chSystemInformationGroup1.setDescription("A collection of objects for displaying and configuring system information pertaining to Call Home.")

chSystemServicePriorityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 40)
)
chSystemServicePriorityGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "callHomeDeviceServicePriority")
)
if mibBuilder.loadTexts:
    chSystemServicePriorityGroup.setStatus("current")
if mibBuilder.loadTexts:
    chSystemServicePriorityGroup.setDescription("A collection of objects for configuring configuring system service priority pertaining to Call Home.")

ccmOnDemandMsgSendControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 41)
)
ccmOnDemandMsgSendControlGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmOnDemandMsgSendAlertGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgSendProfile"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgSendEntPhyIndex"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgSendTrigger"))
)
if mibBuilder.loadTexts:
    ccmOnDemandMsgSendControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmOnDemandMsgSendControlGroup.setDescription("A collection of objects that enable sending on demand Call Home messages.")

ccmOnDemandMsgStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 42)
)
ccmOnDemandMsgStatusGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgServAvailable")
)
if mibBuilder.loadTexts:
    ccmOnDemandMsgStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmOnDemandMsgStatusGroup.setDescription("A collection of object(s) to indicate status of on demand message service on the device.")

ccmSmartCallHomeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 43)
)
ccmSmartCallHomeGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmSmartCallHomeProfile"),
        ("CISCO-CALLHOME-MIB", "ccmSmartCallHomeServiceType"),
        ("CISCO-CALLHOME-MIB", "ccmSmartCallHomeAnalysisCmd"),
        ("CISCO-CALLHOME-MIB", "ccmSmartCallHomeCcoId"),
        ("CISCO-CALLHOME-MIB", "ccmSmartCallHomeTrigger"))
)
if mibBuilder.loadTexts:
    ccmSmartCallHomeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmartCallHomeGroup.setDescription("A collection of objects that enable issuing Smart Call Home messages.")

ccmEventStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 44)
)
ccmEventStatsGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmEventStatsTotal"),
        ("CISCO-CALLHOME-MIB", "ccmEventStatsConfiguration"),
        ("CISCO-CALLHOME-MIB", "ccmEventStatsDiagnostic"),
        ("CISCO-CALLHOME-MIB", "ccmEventStatsEnvironment"),
        ("CISCO-CALLHOME-MIB", "ccmEventStatsInventory"),
        ("CISCO-CALLHOME-MIB", "ccmEventStatsSystemLog"),
        ("CISCO-CALLHOME-MIB", "ccmEventStatsTest"),
        ("CISCO-CALLHOME-MIB", "ccmEventStatsRequest"),
        ("CISCO-CALLHOME-MIB", "ccmEventStatsSendCliOutput"))
)
if mibBuilder.loadTexts:
    ccmEventStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmEventStatsGroup.setDescription("A collection of object(s) indicating statistical information for the Call Home events.")

ccmCallhomeEventsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 46)
)
ccmCallhomeEventsGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmEventDescription"),
        ("CISCO-CALLHOME-MIB", "ccmEventTime"),
        ("CISCO-CALLHOME-MIB", "ccmEventUrgencyLevel"))
)
if mibBuilder.loadTexts:
    ccmCallhomeEventsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallhomeEventsGroup.setDescription("A collection of notification objects required for Call Home events that occurred in the system.")

ccmCallHomeVrfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 47)
)
ccmCallHomeVrfGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmCallHomeVrfName")
)
if mibBuilder.loadTexts:
    ccmCallHomeVrfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeVrfGroup.setDescription("A collection of object(s) to manage VRF information for Call Home feature.")

ccmSmtpServersVrfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 48)
)
ccmSmtpServersVrfGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmSmtpServersUseVrf")
)
if mibBuilder.loadTexts:
    ccmSmtpServersVrfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmSmtpServersVrfGroup.setDescription("A collection of object(s) to manage VRF information for SMTP Servers in Call Home feature.")

ccmHttpProxyServerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 49)
)
ccmHttpProxyServerGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmHttpProxyServerAddrType"),
        ("CISCO-CALLHOME-MIB", "ccmHttpProxyServerAddr"),
        ("CISCO-CALLHOME-MIB", "ccmHttpProxyServerPort"),
        ("CISCO-CALLHOME-MIB", "ccmHttpProxyServerUseEnable"))
)
if mibBuilder.loadTexts:
    ccmHttpProxyServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmHttpProxyServerGroup.setDescription("A collection of objects for displaying and configuring Call Home HTTP proxy server on the devices which support HTTP proxy server for Call Home feature")

ccmHttpTransportVrfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 50)
)
ccmHttpTransportVrfGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmHttpTransportUseVrf")
)
if mibBuilder.loadTexts:
    ccmHttpTransportVrfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmHttpTransportVrfGroup.setDescription("A collection of object(s) to manage VRF information for HTTP transport in Call Home feature.")

ccmSingleSmtpServerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 51)
)
ccmSingleSmtpServerGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "callHomeSmtpServerAddrType"),
        ("CISCO-CALLHOME-MIB", "callHomeSmtpServerAddr"),
        ("CISCO-CALLHOME-MIB", "callHomeSmtpServerPort"),
        ("CISCO-CALLHOME-MIB", "callHomeSmtpServerUseVrf"))
)
if mibBuilder.loadTexts:
    ccmSingleSmtpServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmSingleSmtpServerGroup.setDescription("A collection of objects for displaying and configuring Call Home SMTP server on the devices which support only one SMTP server.")

ccmMessageSourceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 52)
)
ccmMessageSourceGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmMsgSourceIpAddrType"),
        ("CISCO-CALLHOME-MIB", "ccmMsgSourceIpAddr"),
        ("CISCO-CALLHOME-MIB", "ccmMsgSourceInterface"))
)
if mibBuilder.loadTexts:
    ccmMessageSourceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmMessageSourceGroup.setDescription("A collection of objects to manage Call Home message source address.")

ccmCallHomePeriodicMinutesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 53)
)
ccmCallHomePeriodicMinutesGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmPeriodicAlertGroupIntervalMinutes")
)
if mibBuilder.loadTexts:
    ccmCallHomePeriodicMinutesGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomePeriodicMinutesGroup.setDescription("A collection of objects to configure periodic interval in minutes.")

ccmOnDemandCliMsgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 54)
)
ccmOnDemandCliMsgGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmOnDemandCliMsgCliList"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandCliMsgTransport"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandCliMsgEmail"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandCliMsgFormat"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandCliMsgTacServiceReqId"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandCliMsgTrigger"))
)
if mibBuilder.loadTexts:
    ccmOnDemandCliMsgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmOnDemandCliMsgGroup.setDescription("A collection of object(s) to manage on demand Call Home messages with CLI output.")

ccmCallHomeDiagSignatureGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 55)
)
ccmCallHomeDiagSignatureGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmDiagSignatureActive"),
        ("CISCO-CALLHOME-MIB", "ccmDiagSignatureProfileName"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeDiagSignatureType"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeDiagSignatureFuncDescr"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeDiagSignatureRev"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeDiagSignatureSigner"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeDiagSignatureTriggerCount"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeDiagSignatureAvgRuntime"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeDiagSignatureMaxRuntime"))
)
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeDiagSignatureGroup.setDescription("A collection of objects to manage Call Home Diagnostic Signature functionality.")

ccmCallHomeSecurityLevelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 56)
)
ccmCallHomeSecurityLevelGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmCallHomeSecurityLevel")
)
if mibBuilder.loadTexts:
    ccmCallHomeSecurityLevelGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeSecurityLevelGroup.setDescription("A collection of objects to manage security level of Call Home.")

ccmCallHomeAnonymousReportingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 57)
)
ccmCallHomeAnonymousReportingGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmAnonymousReportingEnable")
)
if mibBuilder.loadTexts:
    ccmCallHomeAnonymousReportingGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeAnonymousReportingGroup.setDescription("A collection of objects to manage reporting functionality of Call Home.")

ccmCallHomeAaaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 58)
)
ccmCallHomeAaaGroup.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmAaaAuthEnable"),
        ("CISCO-CALLHOME-MIB", "ccmAaaAuthUserName"))
)
if mibBuilder.loadTexts:
    ccmCallHomeAaaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeAaaGroup.setDescription("A collection of objects to manage AAA functionality for Call Home.")

ccmCallHomeDataPrivacyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 59)
)
ccmCallHomeDataPrivacyGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "callHomeDataPrivacy")
)
if mibBuilder.loadTexts:
    ccmCallHomeDataPrivacyGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccmCallHomeDataPrivacyGroup.setDescription("A collection of objects to scrub senstive data in Call Home messages.")


# Notification objects

ccmSmtpServerFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 0, 1)
)
ccmSmtpServerFailNotif.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmSmtpServersPort")
)
if mibBuilder.loadTexts:
    ccmSmtpServerFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmSmtpServerFailNotif.setDescription("A ccmSmtpServerFailNotif is sent if the device fails on sending an e-mail notification through an SMTP server in ccmSmtpServersTable. For each SMTP server, an agent should not generate more than one ccmSmtpServerFailNotif 'notification-event' in a given time interval (ten seconds is the suggested default). A 'notification-event' is the transmission of a single trap or inform PDU to a list of notification destinations. If within the throttling period, additional failures to send a message through same server occur, then notification-events for these failure should be suppressed by the agent until the current throttling period expires.")

ccmAlertGroupTypeAddedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 0, 2)
)
ccmAlertGroupTypeAddedNotif.setObjects(
    ("CISCO-CALLHOME-MIB", "callHomeAlertGroupName")
)
if mibBuilder.loadTexts:
    ccmAlertGroupTypeAddedNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmAlertGroupTypeAddedNotif.setDescription("A ccmAlertGroupTypeAddedNotif is sent, when a new entry corresponds to the 'callHomeAlertGroupName' object in this notification is added into the callHomeAlertGroupTypeTable.")

ccmAlertGroupTypeDeletedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 0, 3)
)
ccmAlertGroupTypeDeletedNotif.setObjects(
    ("CISCO-CALLHOME-MIB", "callHomeAlertGroupName")
)
if mibBuilder.loadTexts:
    ccmAlertGroupTypeDeletedNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmAlertGroupTypeDeletedNotif.setDescription("A ccmAlertGroupTypeAddedNotif is sent, when an entry corresponds to 'callHomeAlertGroupName' object in this notification is deleted from the callHomeAlertGroupTypeTable.")

ccmSmtpMsgSendFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 0, 4)
)
if mibBuilder.loadTexts:
    ccmSmtpMsgSendFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmSmtpMsgSendFailNotif.setDescription("A ccmSmtpMsgSendFailNotif is generated if the device fails to send an e-mail notification through all of the SMTP servers in ccmSmtpServersTable.")

ccmEventNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 0, 5)
)
ccmEventNotif.setObjects(
      *(("SNMPv2-MIB", "sysName"),
        ("CISCO-CALLHOME-MIB", "ccmEventDescription"),
        ("CISCO-CALLHOME-MIB", "ccmEventTime"),
        ("CISCO-CALLHOME-MIB", "ccmEventUrgencyLevel"))
)
if mibBuilder.loadTexts:
    ccmEventNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmEventNotif.setDescription("This notification is generated every time a Call Home external event is triggered in the system. Internal events like Periodic Configuration and Inventory events do not generate notifications.")


# Notifications groups

ccmMIBNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 9)
)
ccmMIBNotificationsGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmSmtpServerFailNotif")
)
if mibBuilder.loadTexts:
    ccmMIBNotificationsGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ccmMIBNotificationsGroup.setDescription("A collection of notifications.")

ccmMIBNotificationsGroup1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 11)
)
ccmMIBNotificationsGroup1.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmSmtpServerFailNotif"),
        ("CISCO-CALLHOME-MIB", "ccmAlertGroupTypeAddedNotif"),
        ("CISCO-CALLHOME-MIB", "ccmAlertGroupTypeDeletedNotif"))
)
if mibBuilder.loadTexts:
    ccmMIBNotificationsGroup1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmMIBNotificationsGroup1.setDescription("A collection of notifications.")

ccmSmtpMsgSendFailNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 34)
)
ccmSmtpMsgSendFailNotifGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotif")
)
if mibBuilder.loadTexts:
    ccmSmtpMsgSendFailNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmSmtpMsgSendFailNotifGroup.setDescription("A collection of notification(s) for SMTP message send failures.")

ccmEventNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 2, 45)
)
ccmEventNotifGroup.setObjects(
    ("CISCO-CALLHOME-MIB", "ccmEventNotif")
)
if mibBuilder.loadTexts:
    ccmEventNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccmEventNotifGroup.setDescription("A collection of object(s) indicating the Call Home events that occurred in the system.")


# Agent capabilities


# Module compliance

chMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 1, 1)
)
chMIBCompliance.setObjects(
      *(("CISCO-CALLHOME-MIB", "chConfigurationGroup"),
        ("CISCO-CALLHOME-MIB", "chStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "chSystemInformationGroup"),
        ("CISCO-CALLHOME-MIB", "chEmailMsgDispGroup"),
        ("CISCO-CALLHOME-MIB", "chSingleSmtpServerGroup"),
        ("CISCO-CALLHOME-MIB", "chMultipleSmtpServersGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSysLogSeverityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsConfigGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsGroup"))
)
if mibBuilder.loadTexts:
    chMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    chMIBCompliance.setDescription("The compliance statement for entities which implement the Call Home feature. OBJECT ccmSmtpServersAddrType SYNTAX INTEGER { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT callHomeDestProfileName SYNTAX SnmpAdminString (SIZE (1..11)) DESCRIPTION An implementation is only required to support a profile name of size 1 to 11 octets.")

chMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 1, 2)
)
chMIBCompliance1.setObjects(
      *(("CISCO-CALLHOME-MIB", "chConfigurationGroup1"),
        ("CISCO-CALLHOME-MIB", "chStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "chSystemInformationGroup"),
        ("CISCO-CALLHOME-MIB", "chEmailMsgDispGroup"),
        ("CISCO-CALLHOME-MIB", "chSingleSmtpServerGroup"),
        ("CISCO-CALLHOME-MIB", "chMultipleSmtpServersGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSysLogSeverityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsConfigGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsGroup1"))
)
if mibBuilder.loadTexts:
    chMIBCompliance1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    chMIBCompliance1.setDescription("The compliance statement for entities which implement the Call Home feature. OBJECT ccmSmtpServersAddrType SYNTAX INTEGER { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT callHomeDestProfileName SYNTAX SnmpAdminString (SIZE (1..31)) DESCRIPTION An implementation is only required to support a profile name of size 1 to 31 octets.")

chMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 1, 3)
)
chMIBCompliance2.setObjects(
      *(("CISCO-CALLHOME-MIB", "chConfigurationGroup2"),
        ("CISCO-CALLHOME-MIB", "chStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "chSwInventoryInfoGroup"),
        ("CISCO-CALLHOME-MIB", "chSystemInformationGroup"),
        ("CISCO-CALLHOME-MIB", "chEmailMsgDispGroup"),
        ("CISCO-CALLHOME-MIB", "chSingleSmtpServerGroup"),
        ("CISCO-CALLHOME-MIB", "chMultipleSmtpServersGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSysLogSeverityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsConfigGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsGroup1"))
)
if mibBuilder.loadTexts:
    chMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    chMIBCompliance2.setDescription("The compliance statement for entities which implement the Call Home feature. OBJECT ccmSmtpServersAddrType SYNTAX INTEGER { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT callHomeDestProfileName SYNTAX SnmpAdminString (SIZE (1..31)) DESCRIPTION An implementation is only required to support a profile name of size 1 to 31 octets.")

chMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 1, 4)
)
chMIBCompliance3.setObjects(
      *(("CISCO-CALLHOME-MIB", "chConfigurationGroup2"),
        ("CISCO-CALLHOME-MIB", "chStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "chSystemInformationGroup"),
        ("CISCO-CALLHOME-MIB", "chEmailMsgDispGroup"),
        ("CISCO-CALLHOME-MIB", "chSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chPeriodicSwInventoryInfoGroup"),
        ("CISCO-CALLHOME-MIB", "chSingleSmtpServerGroup"),
        ("CISCO-CALLHOME-MIB", "chMultipleSmtpServersGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSysLogSeverityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsConfigGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsGroup1"))
)
if mibBuilder.loadTexts:
    chMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    chMIBCompliance3.setDescription("The compliance statement for entities which implement the Call Home feature. OBJECT ccmSmtpServersAddrType SYNTAX INTEGER { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT callHomeDestProfileName SYNTAX SnmpAdminString (SIZE (1..31)) DESCRIPTION An implementation is only required to support a profile name of size 1 to 31 octets.")

chMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 1, 5)
)
chMIBCompliance4.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmConfigurationGroup3"),
        ("CISCO-CALLHOME-MIB", "chStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "chSystemInformationGroup1"),
        ("CISCO-CALLHOME-MIB", "chSystemServicePriorityGroup"),
        ("CISCO-CALLHOME-MIB", "chEmailMsgDispGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertActionGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileMessageLevelGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileActivationGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileTestGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileAlertGroupsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileAlertGroupControlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmThrottleConfigurationGroup"),
        ("CISCO-CALLHOME-MIB", "chSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chPeriodicSwInventoryInfoGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chSingleSmtpServerGroup"),
        ("CISCO-CALLHOME-MIB", "chMultipleSmtpServersGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServersPriorityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSysLogSeverityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsConfigGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsGroup1"),
        ("CISCO-CALLHOME-MIB", "ccmHttpCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSeverityAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPatternAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertGroupCapabilityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmUserDefCmdGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifCtrlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertHCStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertRateLimitGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServerStatusGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileHiMessageSizeGroup"))
)
if mibBuilder.loadTexts:
    chMIBCompliance4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    chMIBCompliance4.setDescription("The compliance statement for entities which implement the Call Home feature. OBJECT ccmSmtpServersAddrType SYNTAX INTEGER { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT callHomeDestProfileName SYNTAX SnmpAdminString (SIZE (1..31)) DESCRIPTION An implementation is only required to support a profile name of size 1 to 31 octets.")

chMIBCompliance5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 1, 6)
)
chMIBCompliance5.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmConfigurationGroup3"),
        ("CISCO-CALLHOME-MIB", "chStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "chSystemInformationGroup1"),
        ("CISCO-CALLHOME-MIB", "chSystemServicePriorityGroup"),
        ("CISCO-CALLHOME-MIB", "chEmailMsgDispGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertActionGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileMessageLevelGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileActivationGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileTestGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileAlertGroupsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileAlertGroupControlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmThrottleConfigurationGroup"),
        ("CISCO-CALLHOME-MIB", "chSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chPeriodicSwInventoryInfoGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chSingleSmtpServerGroup"),
        ("CISCO-CALLHOME-MIB", "chMultipleSmtpServersGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServersPriorityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSysLogSeverityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsConfigGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsGroup1"),
        ("CISCO-CALLHOME-MIB", "ccmHttpCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSeverityAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPatternAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertGroupCapabilityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmUserDefCmdGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifCtrlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertHCStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertRateLimitGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServerStatusGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileHiMessageSizeGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgSendControlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgStatusGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmartCallHomeGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventStatsGroup"))
)
if mibBuilder.loadTexts:
    chMIBCompliance5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    chMIBCompliance5.setDescription("The compliance statement for entities which implement the Call Home feature. OBJECT ccmSmtpServersAddrType SYNTAX INTEGER { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses.")

chMIBCompliance6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 1, 7)
)
chMIBCompliance6.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmConfigurationGroup3"),
        ("CISCO-CALLHOME-MIB", "chStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "chSystemInformationGroup1"),
        ("CISCO-CALLHOME-MIB", "chSystemServicePriorityGroup"),
        ("CISCO-CALLHOME-MIB", "chEmailMsgDispGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertActionGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileMessageLevelGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileActivationGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileTestGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileAlertGroupsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileAlertGroupControlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmThrottleConfigurationGroup"),
        ("CISCO-CALLHOME-MIB", "chSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chPeriodicSwInventoryInfoGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chSingleSmtpServerGroup"),
        ("CISCO-CALLHOME-MIB", "chMultipleSmtpServersGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServersPriorityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSysLogSeverityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsConfigGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsGroup1"),
        ("CISCO-CALLHOME-MIB", "ccmHttpCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSeverityAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPatternAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertGroupCapabilityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmUserDefCmdGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifCtrlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertHCStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertRateLimitGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServerStatusGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileHiMessageSizeGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgSendControlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgStatusGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmartCallHomeGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventStatsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventNotifGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallhomeEventsGroup"))
)
if mibBuilder.loadTexts:
    chMIBCompliance6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    chMIBCompliance6.setDescription("The compliance statement for entities which implement the Call Home feature. It is deprecated and superseded by chMIBCompliance7 statement. OBJECT ccmSmtpServersAddrType SYNTAX INTEGER { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses.")

chMIBCompliance7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 1, 8)
)
chMIBCompliance7.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmConfigurationGroup3"),
        ("CISCO-CALLHOME-MIB", "chStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "chSystemInformationGroup1"),
        ("CISCO-CALLHOME-MIB", "chSystemServicePriorityGroup"),
        ("CISCO-CALLHOME-MIB", "chEmailMsgDispGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertActionGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileMessageLevelGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileActivationGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileTestGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileAlertGroupsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileAlertGroupControlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmThrottleConfigurationGroup"),
        ("CISCO-CALLHOME-MIB", "chSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chPeriodicSwInventoryInfoGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chSingleSmtpServerGroup"),
        ("CISCO-CALLHOME-MIB", "chMultipleSmtpServersGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServersPriorityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSysLogSeverityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsConfigGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsGroup1"),
        ("CISCO-CALLHOME-MIB", "ccmHttpCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSeverityAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPatternAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertGroupCapabilityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmUserDefCmdGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifCtrlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertHCStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertRateLimitGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServerStatusGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileHiMessageSizeGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgSendControlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgStatusGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmartCallHomeGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventStatsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventNotifGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallhomeEventsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeVrfGroup"))
)
if mibBuilder.loadTexts:
    chMIBCompliance7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    chMIBCompliance7.setDescription("The compliance statement for entities which implement the Call Home feature. OBJECT ccmSmtpServersAddrType SYNTAX INTEGER { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses.")

chMIBCompliance8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 1, 9)
)
chMIBCompliance8.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmConfigurationGroup3"),
        ("CISCO-CALLHOME-MIB", "chStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "chSystemInformationGroup1"),
        ("CISCO-CALLHOME-MIB", "chSystemServicePriorityGroup"),
        ("CISCO-CALLHOME-MIB", "chEmailMsgDispGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertActionGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileMessageLevelGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileActivationGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileTestGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileAlertGroupsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileAlertGroupControlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmThrottleConfigurationGroup"),
        ("CISCO-CALLHOME-MIB", "chSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chPeriodicSwInventoryInfoGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chMultipleSmtpServersGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServersPriorityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSysLogSeverityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsConfigGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsGroup1"),
        ("CISCO-CALLHOME-MIB", "ccmHttpCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSeverityAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPatternAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertGroupCapabilityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmUserDefCmdGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifCtrlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertHCStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertRateLimitGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServerStatusGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileHiMessageSizeGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgSendControlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgStatusGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmartCallHomeGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventStatsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventNotifGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallhomeEventsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmHttpProxyServerGroup"),
        ("CISCO-CALLHOME-MIB", "ccmHttpTransportVrfGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeVrfGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServersVrfGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSingleSmtpServerGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMessageSourceGroup"))
)
if mibBuilder.loadTexts:
    chMIBCompliance8.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    chMIBCompliance8.setDescription("The compliance statement for entities which implement the Call Home feature. OBJECT ccmSmtpServersAddrType SYNTAX INTEGER { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses.")

chMIBCompliance9 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 1, 10)
)
chMIBCompliance9.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmConfigurationGroup3"),
        ("CISCO-CALLHOME-MIB", "chStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "chSystemInformationGroup1"),
        ("CISCO-CALLHOME-MIB", "chSystemServicePriorityGroup"),
        ("CISCO-CALLHOME-MIB", "chEmailMsgDispGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertActionGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileMessageLevelGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileActivationGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileTestGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileAlertGroupsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileAlertGroupControlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmThrottleConfigurationGroup"),
        ("CISCO-CALLHOME-MIB", "chSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chPeriodicSwInventoryInfoGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chMultipleSmtpServersGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServersPriorityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSysLogSeverityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsConfigGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsGroup1"),
        ("CISCO-CALLHOME-MIB", "ccmHttpCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSeverityAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPatternAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertGroupCapabilityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmUserDefCmdGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifCtrlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertHCStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertRateLimitGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServerStatusGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileHiMessageSizeGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgSendControlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgStatusGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmartCallHomeGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventStatsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventNotifGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallhomeEventsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmHttpProxyServerGroup"),
        ("CISCO-CALLHOME-MIB", "ccmHttpTransportVrfGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeVrfGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServersVrfGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSingleSmtpServerGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMessageSourceGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomePeriodicMinutesGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandCliMsgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeDiagSignatureGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeSecurityLevelGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeAnonymousReportingGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeAaaGroup"))
)
if mibBuilder.loadTexts:
    chMIBCompliance9.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    chMIBCompliance9.setDescription("The compliance statement for entities which implement the Call Home feature. OBJECT ccmSmtpServersAddrType SYNTAX INTEGER { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses.")

chMIBCompliance10 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 300, 2, 1, 11)
)
chMIBCompliance10.setObjects(
      *(("CISCO-CALLHOME-MIB", "ccmConfigurationGroup3"),
        ("CISCO-CALLHOME-MIB", "chStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "chSystemInformationGroup1"),
        ("CISCO-CALLHOME-MIB", "chSystemServicePriorityGroup"),
        ("CISCO-CALLHOME-MIB", "chEmailMsgDispGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertActionGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileMessageLevelGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileActivationGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileTestGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileAlertGroupsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileAlertGroupControlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmThrottleConfigurationGroup"),
        ("CISCO-CALLHOME-MIB", "chSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chPeriodicSwInventoryInfoGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicSwInventoryInfoGroup1"),
        ("CISCO-CALLHOME-MIB", "chMultipleSmtpServersGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServersPriorityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSysLogSeverityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsConfigGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMIBNotificationsGroup1"),
        ("CISCO-CALLHOME-MIB", "ccmHttpCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSeverityAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPeriodicAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmPatternAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventAlertGroupCfgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertGroupCapabilityGroup"),
        ("CISCO-CALLHOME-MIB", "ccmUserDefCmdGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifCtrlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpMsgSendFailNotifGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertHCStatisticsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmAlertRateLimitGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServerStatusGroup"),
        ("CISCO-CALLHOME-MIB", "ccmProfileHiMessageSizeGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgSendControlGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandMsgStatusGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmartCallHomeGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventStatsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmEventNotifGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallhomeEventsGroup"),
        ("CISCO-CALLHOME-MIB", "ccmHttpProxyServerGroup"),
        ("CISCO-CALLHOME-MIB", "ccmHttpTransportVrfGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeVrfGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSmtpServersVrfGroup"),
        ("CISCO-CALLHOME-MIB", "ccmSingleSmtpServerGroup"),
        ("CISCO-CALLHOME-MIB", "ccmMessageSourceGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomePeriodicMinutesGroup"),
        ("CISCO-CALLHOME-MIB", "ccmOnDemandCliMsgGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeDiagSignatureGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeSecurityLevelGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeAnonymousReportingGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeAaaGroup"),
        ("CISCO-CALLHOME-MIB", "ccmCallHomeDataPrivacyGroup"))
)
if mibBuilder.loadTexts:
    chMIBCompliance10.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    chMIBCompliance10.setDescription("The compliance statement for entities which implement the Call Home feature. OBJECT ccmSmtpServersAddrType SYNTAX INTEGER { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CALLHOME-MIB",
    **{"CallHomeAlert": CallHomeAlert,
       "CallHomeMsgFormat": CallHomeMsgFormat,
       "CallHomeTransportMethod": CallHomeTransportMethod,
       "CallHomeMsgLevel": CallHomeMsgLevel,
       "AlertGroupList": AlertGroupList,
       "CallHomeDataPrivacyLevel": CallHomeDataPrivacyLevel,
       "ciscoCallHomeMIB": ciscoCallHomeMIB,
       "ccmCallHomeNotifications": ccmCallHomeNotifications,
       "ccmSmtpServerFailNotif": ccmSmtpServerFailNotif,
       "ccmAlertGroupTypeAddedNotif": ccmAlertGroupTypeAddedNotif,
       "ccmAlertGroupTypeDeletedNotif": ccmAlertGroupTypeDeletedNotif,
       "ccmSmtpMsgSendFailNotif": ccmSmtpMsgSendFailNotif,
       "ccmEventNotif": ccmEventNotif,
       "ciscoCallHomeMIBObjects": ciscoCallHomeMIBObjects,
       "ccmCallHomeConfiguration": ccmCallHomeConfiguration,
       "callHomeEnable": callHomeEnable,
       "sysContactPhoneNumber": sysContactPhoneNumber,
       "sysContactEmailAddress": sysContactEmailAddress,
       "sysStreetAddress": sysStreetAddress,
       "callHomeCustomerId": callHomeCustomerId,
       "callHomeContractId": callHomeContractId,
       "callHomeSiteId": callHomeSiteId,
       "callHomeDeviceServicePriority": callHomeDeviceServicePriority,
       "callHomeAlertAction": callHomeAlertAction,
       "callHomeAlertActionStatus": callHomeAlertActionStatus,
       "callHomeAlertActionFailureCause": callHomeAlertActionFailureCause,
       "callHomeDestProfileTable": callHomeDestProfileTable,
       "callHomeDestProfileEntry": callHomeDestProfileEntry,
       "callHomeDestProfileName": callHomeDestProfileName,
       "callHomeDestProfileMsgFormat": callHomeDestProfileMsgFormat,
       "callHomeDestProfileMaxMsgSize": callHomeDestProfileMaxMsgSize,
       "callHomeDestProfileTrnsprtMthd": callHomeDestProfileTrnsprtMthd,
       "callHomeDestProfileStatus": callHomeDestProfileStatus,
       "callHomeDestProfileMsgLevel": callHomeDestProfileMsgLevel,
       "callHomeDestProfileAlertGroups": callHomeDestProfileAlertGroups,
       "callHomeDestProfileActive": callHomeDestProfileActive,
       "callHomeDestProfileHiMaxMsgSize": callHomeDestProfileHiMaxMsgSize,
       "callHomeEmailAddrTblMaxEntries": callHomeEmailAddrTblMaxEntries,
       "callHomeDestEmailAddressTable": callHomeDestEmailAddressTable,
       "callHomeDestEmailAddressEntry": callHomeDestEmailAddressEntry,
       "callHomeDestEmailAddressIndex": callHomeDestEmailAddressIndex,
       "callHomeDestEmailAddress": callHomeDestEmailAddress,
       "callHomeDestEmailAddressStatus": callHomeDestEmailAddressStatus,
       "callHomeDestType": callHomeDestType,
       "callHomeDestHttpUrl": callHomeDestHttpUrl,
       "callHomeEmailFrom": callHomeEmailFrom,
       "callHomeEmailReplyTo": callHomeEmailReplyTo,
       "callHomeEmailMsgDispNotification": callHomeEmailMsgDispNotification,
       "callHomeSmtpServerAddrType": callHomeSmtpServerAddrType,
       "callHomeSmtpServerAddr": callHomeSmtpServerAddr,
       "callHomeSmtpServerPort": callHomeSmtpServerPort,
       "ccmSmtpServersTblMaxEntries": ccmSmtpServersTblMaxEntries,
       "ccmSmtpServersTable": ccmSmtpServersTable,
       "ccmSmtpServersEntry": ccmSmtpServersEntry,
       "ccmSmtpServersAddrType": ccmSmtpServersAddrType,
       "ccmSmtpServersAddr": ccmSmtpServersAddr,
       "ccmSmtpServersPort": ccmSmtpServersPort,
       "ccmSmtpServersStatus": ccmSmtpServersStatus,
       "ccmSmtpServersPriority": ccmSmtpServersPriority,
       "ccmSmtpServersUseVrf": ccmSmtpServersUseVrf,
       "ccmSysLogSeverity": ccmSysLogSeverity,
       "ccmEnableSmtpServerNotif": ccmEnableSmtpServerNotif,
       "callHomeAlertGroupTypeTable": callHomeAlertGroupTypeTable,
       "callHomeAlertGroupTypeEntry": callHomeAlertGroupTypeEntry,
       "callHomeAlertGroupTypeIndex": callHomeAlertGroupTypeIndex,
       "callHomeAlertGroupName": callHomeAlertGroupName,
       "callHomeAlertGroupEnable": callHomeAlertGroupEnable,
       "callHomeAlertGroupCapability": callHomeAlertGroupCapability,
       "callHomeSwInventoryTable": callHomeSwInventoryTable,
       "callHomeSwInventoryEntry": callHomeSwInventoryEntry,
       "callHomeSwServiceName": callHomeSwServiceName,
       "callHomeInventoryNVPairIndex": callHomeInventoryNVPairIndex,
       "callHomeInventoryInfoName": callHomeInventoryInfoName,
       "callHomeInventoryInfoValue": callHomeInventoryInfoValue,
       "ccmPeriodicSwInventoryMsgEnable": ccmPeriodicSwInventoryMsgEnable,
       "ccmPeriodicSwInventoryTimeFrame": ccmPeriodicSwInventoryTimeFrame,
       "ccmMsgThrottlingEnable": ccmMsgThrottlingEnable,
       "ccmCallHomeAlertGroupCfg": ccmCallHomeAlertGroupCfg,
       "ccmSeverityAlertGroupTable": ccmSeverityAlertGroupTable,
       "ccmSeverityAlertGroupEntry": ccmSeverityAlertGroupEntry,
       "ccmAlertGroupSeverity": ccmAlertGroupSeverity,
       "ccmPeriodicAlertGroupTable": ccmPeriodicAlertGroupTable,
       "ccmPeriodicAlertGroupEntry": ccmPeriodicAlertGroupEntry,
       "ccmPeriodicAlertGroupInterval": ccmPeriodicAlertGroupInterval,
       "ccmPeriodicAlertGroupDayOfWeek": ccmPeriodicAlertGroupDayOfWeek,
       "ccmPeriodicAlertGroupDayOfMonth": ccmPeriodicAlertGroupDayOfMonth,
       "ccmPeriodicAlertGroupHour": ccmPeriodicAlertGroupHour,
       "ccmPeriodicAlertGroupMinute": ccmPeriodicAlertGroupMinute,
       "ccmPeriodicAlertGroupEnable": ccmPeriodicAlertGroupEnable,
       "ccmPeriodicAlertGroupIntervalMinutes": ccmPeriodicAlertGroupIntervalMinutes,
       "ccmMaxSyslogAlertGroupPatterns": ccmMaxSyslogAlertGroupPatterns,
       "ccmPatternAlertGroupTable": ccmPatternAlertGroupTable,
       "ccmPatternAlertGroupEntry": ccmPatternAlertGroupEntry,
       "ccmAlertGroupPattern": ccmAlertGroupPattern,
       "ccmPatternAlertGroupSeverity": ccmPatternAlertGroupSeverity,
       "ccmPatternAlertGroupStorage": ccmPatternAlertGroupStorage,
       "ccmPatternAlertGroupStatus": ccmPatternAlertGroupStatus,
       "callHomeUserDefMaxCmds": callHomeUserDefMaxCmds,
       "callHomeUserDefCmdTable": callHomeUserDefCmdTable,
       "callHomeUserDefCmdEntry": callHomeUserDefCmdEntry,
       "callHomeUserDefCmdIndex": callHomeUserDefCmdIndex,
       "callHomeUserDefCmdName": callHomeUserDefCmdName,
       "callHomeUserDefCmdRowStatus": callHomeUserDefCmdRowStatus,
       "ccmEventAlertGroupTable": ccmEventAlertGroupTable,
       "ccmEventAlertGroupEntry": ccmEventAlertGroupEntry,
       "ccmEventAlertGroupEnable": ccmEventAlertGroupEnable,
       "ccmEventAlertGroupOperSeverity": ccmEventAlertGroupOperSeverity,
       "ccmCallHomeProfileTestControl": ccmCallHomeProfileTestControl,
       "ccmDestProfileTestTable": ccmDestProfileTestTable,
       "ccmDestProfileTestEntry": ccmDestProfileTestEntry,
       "ccmDestProfileTestTrigger": ccmDestProfileTestTrigger,
       "ccmDestProfileTestMessage": ccmDestProfileTestMessage,
       "ccmDestProfileTestStatus": ccmDestProfileTestStatus,
       "ccmDestProfileTestFailureCause": ccmDestProfileTestFailureCause,
       "ccmCallHomeNotifConfig": ccmCallHomeNotifConfig,
       "ccmSmtpMsgSendFailNotifEnable": ccmSmtpMsgSendFailNotifEnable,
       "ccmPeriodicSwInventoryCfg": ccmPeriodicSwInventoryCfg,
       "ccmPeriodicSwInventoryTimeOfDay": ccmPeriodicSwInventoryTimeOfDay,
       "ccmAlertRateLimit": ccmAlertRateLimit,
       "ccmHttpProxyServerAddrType": ccmHttpProxyServerAddrType,
       "ccmHttpProxyServerAddr": ccmHttpProxyServerAddr,
       "ccmHttpProxyServerPort": ccmHttpProxyServerPort,
       "ccmHttpProxyServerUseEnable": ccmHttpProxyServerUseEnable,
       "callHomeSmtpServerUseVrf": callHomeSmtpServerUseVrf,
       "ccmHttpTransportUseVrf": ccmHttpTransportUseVrf,
       "callHomeDataPrivacy": callHomeDataPrivacy,
       "ccmCallHomeStats": ccmCallHomeStats,
       "callHomeLastAlertSent": callHomeLastAlertSent,
       "callHomeAlerts": callHomeAlerts,
       "callHomeHCAlerts": callHomeHCAlerts,
       "ccmAlertsDropped": ccmAlertsDropped,
       "ccmEventStatsTable": ccmEventStatsTable,
       "ccmEventStatsEntry": ccmEventStatsEntry,
       "ccmEventStatsTypeIndex": ccmEventStatsTypeIndex,
       "ccmEventStatsMsgTypeIndex": ccmEventStatsMsgTypeIndex,
       "ccmEventStatsTotal": ccmEventStatsTotal,
       "ccmEventStatsConfiguration": ccmEventStatsConfiguration,
       "ccmEventStatsDiagnostic": ccmEventStatsDiagnostic,
       "ccmEventStatsEnvironment": ccmEventStatsEnvironment,
       "ccmEventStatsInventory": ccmEventStatsInventory,
       "ccmEventStatsSystemLog": ccmEventStatsSystemLog,
       "ccmEventStatsTest": ccmEventStatsTest,
       "ccmEventStatsRequest": ccmEventStatsRequest,
       "ccmEventStatsSendCliOutput": ccmEventStatsSendCliOutput,
       "ccmCallHomeStatus": ccmCallHomeStatus,
       "ccmSmtpServerStatusTimeStamp": ccmSmtpServerStatusTimeStamp,
       "ccmSmtpServerStatusInitiate": ccmSmtpServerStatusInitiate,
       "ccmSmtpServerStatusResult": ccmSmtpServerStatusResult,
       "ccmSmtpServerStatusTable": ccmSmtpServerStatusTable,
       "ccmSmtpServerStatusEntry": ccmSmtpServerStatusEntry,
       "ccmSmtpServerStatusAvailability": ccmSmtpServerStatusAvailability,
       "ccmOnDemandMsgServAvailable": ccmOnDemandMsgServAvailable,
       "ccmCallHomeOnDemandActions": ccmCallHomeOnDemandActions,
       "ccmOnDemandMsgSendControl": ccmOnDemandMsgSendControl,
       "ccmOnDemandMsgSendAlertGroup": ccmOnDemandMsgSendAlertGroup,
       "ccmOnDemandMsgSendProfile": ccmOnDemandMsgSendProfile,
       "ccmOnDemandMsgSendEntPhyIndex": ccmOnDemandMsgSendEntPhyIndex,
       "ccmOnDemandMsgSendTrigger": ccmOnDemandMsgSendTrigger,
       "ccmOnDemandCliMsgControl": ccmOnDemandCliMsgControl,
       "ccmOnDemandCliMsgCliList": ccmOnDemandCliMsgCliList,
       "ccmOnDemandCliMsgTransport": ccmOnDemandCliMsgTransport,
       "ccmOnDemandCliMsgEmail": ccmOnDemandCliMsgEmail,
       "ccmOnDemandCliMsgFormat": ccmOnDemandCliMsgFormat,
       "ccmOnDemandCliMsgTacServiceReqId": ccmOnDemandCliMsgTacServiceReqId,
       "ccmOnDemandCliMsgTrigger": ccmOnDemandCliMsgTrigger,
       "ccmSmartCallHomeActions": ccmSmartCallHomeActions,
       "ccmSmartCallHomeProfile": ccmSmartCallHomeProfile,
       "ccmSmartCallHomeServiceType": ccmSmartCallHomeServiceType,
       "ccmSmartCallHomeAnalysisCmd": ccmSmartCallHomeAnalysisCmd,
       "ccmSmartCallHomeCcoId": ccmSmartCallHomeCcoId,
       "ccmSmartCallHomeTrigger": ccmSmartCallHomeTrigger,
       "ccmCallHomeVrf": ccmCallHomeVrf,
       "ccmCallHomeVrfName": ccmCallHomeVrfName,
       "ccmCallHomeMessageSource": ccmCallHomeMessageSource,
       "ccmMsgSourceIpAddrType": ccmMsgSourceIpAddrType,
       "ccmMsgSourceIpAddr": ccmMsgSourceIpAddr,
       "ccmMsgSourceInterface": ccmMsgSourceInterface,
       "ccmCallhomeEvents": ccmCallhomeEvents,
       "ccmEventDescription": ccmEventDescription,
       "ccmEventTime": ccmEventTime,
       "ccmEventUrgencyLevel": ccmEventUrgencyLevel,
       "ccmCallHomeDiagSignature": ccmCallHomeDiagSignature,
       "ccmDiagSignatureActive": ccmDiagSignatureActive,
       "ccmDiagSignatureProfileName": ccmDiagSignatureProfileName,
       "ccmCallHomeDiagSignatureInfoTable": ccmCallHomeDiagSignatureInfoTable,
       "ccmCallHomeDiagSignatureInfoEntry": ccmCallHomeDiagSignatureInfoEntry,
       "ccmCallHomeDiagSignatureName": ccmCallHomeDiagSignatureName,
       "ccmCallHomeDiagSignatureType": ccmCallHomeDiagSignatureType,
       "ccmCallHomeDiagSignatureFuncDescr": ccmCallHomeDiagSignatureFuncDescr,
       "ccmCallHomeDiagSignatureRev": ccmCallHomeDiagSignatureRev,
       "ccmCallHomeDiagSignatureSigner": ccmCallHomeDiagSignatureSigner,
       "ccmCallHomeDiagSignatureTriggerCount": ccmCallHomeDiagSignatureTriggerCount,
       "ccmCallHomeDiagSignatureAvgRuntime": ccmCallHomeDiagSignatureAvgRuntime,
       "ccmCallHomeDiagSignatureMaxRuntime": ccmCallHomeDiagSignatureMaxRuntime,
       "ccmCallHomeSecurity": ccmCallHomeSecurity,
       "ccmCallHomeSecurityLevel": ccmCallHomeSecurityLevel,
       "ccmCallHomeReporting": ccmCallHomeReporting,
       "ccmAnonymousReportingEnable": ccmAnonymousReportingEnable,
       "ccmCallHomeHttpProxy": ccmCallHomeHttpProxy,
       "ccmCallHomeAaa": ccmCallHomeAaa,
       "ccmAaaAuthEnable": ccmAaaAuthEnable,
       "ccmAaaAuthUserName": ccmAaaAuthUserName,
       "chMIBConformance": chMIBConformance,
       "chMIBCompliances": chMIBCompliances,
       "chMIBCompliance": chMIBCompliance,
       "chMIBCompliance1": chMIBCompliance1,
       "chMIBCompliance2": chMIBCompliance2,
       "chMIBCompliance3": chMIBCompliance3,
       "chMIBCompliance4": chMIBCompliance4,
       "chMIBCompliance5": chMIBCompliance5,
       "chMIBCompliance6": chMIBCompliance6,
       "chMIBCompliance7": chMIBCompliance7,
       "chMIBCompliance8": chMIBCompliance8,
       "chMIBCompliance9": chMIBCompliance9,
       "chMIBCompliance10": chMIBCompliance10,
       "chMIBGroups": chMIBGroups,
       "chSystemInformationGroup": chSystemInformationGroup,
       "chConfigurationGroup": chConfigurationGroup,
       "chEmailMsgDispGroup": chEmailMsgDispGroup,
       "chSingleSmtpServerGroup": chSingleSmtpServerGroup,
       "chMultipleSmtpServersGroup": chMultipleSmtpServersGroup,
       "chStatisticsGroup": chStatisticsGroup,
       "ccmSysLogSeverityGroup": ccmSysLogSeverityGroup,
       "ccmMIBNotificationsConfigGroup": ccmMIBNotificationsConfigGroup,
       "ccmMIBNotificationsGroup": ccmMIBNotificationsGroup,
       "chConfigurationGroup1": chConfigurationGroup1,
       "ccmMIBNotificationsGroup1": ccmMIBNotificationsGroup1,
       "chConfigurationGroup2": chConfigurationGroup2,
       "chSwInventoryInfoGroup": chSwInventoryInfoGroup,
       "chPeriodicSwInventoryInfoGroup": chPeriodicSwInventoryInfoGroup,
       "chSwInventoryInfoGroup1": chSwInventoryInfoGroup1,
       "ccmUserDefCmdGroup": ccmUserDefCmdGroup,
       "ccmPeriodicSwInventoryInfoGroup1": ccmPeriodicSwInventoryInfoGroup1,
       "ccmConfigurationGroup3": ccmConfigurationGroup3,
       "ccmAlertActionGroup": ccmAlertActionGroup,
       "ccmProfileMessageLevelGroup": ccmProfileMessageLevelGroup,
       "ccmProfileActivationGroup": ccmProfileActivationGroup,
       "ccmProfileTestGroup": ccmProfileTestGroup,
       "ccmProfileAlertGroupsGroup": ccmProfileAlertGroupsGroup,
       "ccmProfileAlertGroupControlGroup": ccmProfileAlertGroupControlGroup,
       "ccmThrottleConfigurationGroup": ccmThrottleConfigurationGroup,
       "ccmSmtpServersPriorityGroup": ccmSmtpServersPriorityGroup,
       "ccmAlertGroupCapabilityGroup": ccmAlertGroupCapabilityGroup,
       "ccmHttpCfgGroup": ccmHttpCfgGroup,
       "ccmSeverityAlertGroupCfgGroup": ccmSeverityAlertGroupCfgGroup,
       "ccmPeriodicAlertGroupCfgGroup": ccmPeriodicAlertGroupCfgGroup,
       "ccmPatternAlertGroupCfgGroup": ccmPatternAlertGroupCfgGroup,
       "ccmEventAlertGroupCfgGroup": ccmEventAlertGroupCfgGroup,
       "ccmSmtpMsgSendFailNotifCtrlGroup": ccmSmtpMsgSendFailNotifCtrlGroup,
       "ccmSmtpMsgSendFailNotifGroup": ccmSmtpMsgSendFailNotifGroup,
       "ccmAlertHCStatisticsGroup": ccmAlertHCStatisticsGroup,
       "ccmAlertRateLimitGroup": ccmAlertRateLimitGroup,
       "ccmSmtpServerStatusGroup": ccmSmtpServerStatusGroup,
       "ccmProfileHiMessageSizeGroup": ccmProfileHiMessageSizeGroup,
       "chSystemInformationGroup1": chSystemInformationGroup1,
       "chSystemServicePriorityGroup": chSystemServicePriorityGroup,
       "ccmOnDemandMsgSendControlGroup": ccmOnDemandMsgSendControlGroup,
       "ccmOnDemandMsgStatusGroup": ccmOnDemandMsgStatusGroup,
       "ccmSmartCallHomeGroup": ccmSmartCallHomeGroup,
       "ccmEventStatsGroup": ccmEventStatsGroup,
       "ccmEventNotifGroup": ccmEventNotifGroup,
       "ccmCallhomeEventsGroup": ccmCallhomeEventsGroup,
       "ccmCallHomeVrfGroup": ccmCallHomeVrfGroup,
       "ccmSmtpServersVrfGroup": ccmSmtpServersVrfGroup,
       "ccmHttpProxyServerGroup": ccmHttpProxyServerGroup,
       "ccmHttpTransportVrfGroup": ccmHttpTransportVrfGroup,
       "ccmSingleSmtpServerGroup": ccmSingleSmtpServerGroup,
       "ccmMessageSourceGroup": ccmMessageSourceGroup,
       "ccmCallHomePeriodicMinutesGroup": ccmCallHomePeriodicMinutesGroup,
       "ccmOnDemandCliMsgGroup": ccmOnDemandCliMsgGroup,
       "ccmCallHomeDiagSignatureGroup": ccmCallHomeDiagSignatureGroup,
       "ccmCallHomeSecurityLevelGroup": ccmCallHomeSecurityLevelGroup,
       "ccmCallHomeAnonymousReportingGroup": ccmCallHomeAnonymousReportingGroup,
       "ccmCallHomeAaaGroup": ccmCallHomeAaaGroup,
       "ccmCallHomeDataPrivacyGroup": ccmCallHomeDataPrivacyGroup}
)
