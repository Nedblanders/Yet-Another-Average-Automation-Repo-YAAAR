# SNMP MIB module (CISCO-VOICE-APPS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VOICE-APPS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:15:27 2026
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
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoVoiceAppsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 190)
)
if mibBuilder.loadTexts:
    ciscoVoiceAppsMIB.setRevisions(
        ("2005-12-22 00:00",
         "2001-02-26 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVoiceAppsMIB.setLastUpdated("200512220000Z")
if mibBuilder.loadTexts:
    ciscoVoiceAppsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVoiceAppsMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-selsius@cisco.com")
if mibBuilder.loadTexts:
    ciscoVoiceAppsMIB.setDescription("The MIB Module for the management of Cisco Voice Applications. This MIB is designed to work in conjunction with the SYSAPPL-MIB to provide status monitoring, provisioning and notification.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoVoiceAppsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoVoiceAppsMIBObjects = _CiscoVoiceAppsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1)
)
_CvaGeneralInfo_ObjectIdentity = ObjectIdentity
cvaGeneralInfo = _CvaGeneralInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 1)
)
_CvaWorkflowInstallTable_Object = MibTable
cvaWorkflowInstallTable = _CvaWorkflowInstallTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvaWorkflowInstallTable.setStatus("current")
if mibBuilder.loadTexts:
    cvaWorkflowInstallTable.setDescription("The table containing the list of installed Workflow applications provisioned on the media server. For instance, this table may contain an entry for each of the Auto Attendant(AA) or Integrated Contact Distribution(ICD) application installed on the Cisco Workflow Application.")
_CvaWorkflowInstallEntry_Object = MibTableRow
cvaWorkflowInstallEntry = _CvaWorkflowInstallEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 1, 1, 1)
)
cvaWorkflowInstallEntry.setIndexNames(
    (0, "CISCO-VOICE-APPS-MIB", "cvaWorkflowInstallIndex"),
)
if mibBuilder.loadTexts:
    cvaWorkflowInstallEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvaWorkflowInstallEntry.setDescription("An entry (conceptual row) in the Workflow Installation Table, containing information associated with the Cisco Workflow Application. This entry is created when a workflow application is installed via the application Administration page.")
_CvaWorkflowInstallIndex_Type = Unsigned32
_CvaWorkflowInstallIndex_Object = MibTableColumn
cvaWorkflowInstallIndex = _CvaWorkflowInstallIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 1, 1, 1, 1),
    _CvaWorkflowInstallIndex_Type()
)
cvaWorkflowInstallIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvaWorkflowInstallIndex.setStatus("current")
if mibBuilder.loadTexts:
    cvaWorkflowInstallIndex.setDescription("An arbitrary integer which uniquely identifies an Workflow Application.")


class _CvaWorkflowInstallName_Type(SnmpAdminString):
    """Custom type cvaWorkflowInstallName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CvaWorkflowInstallName_Type.__name__ = "SnmpAdminString"
_CvaWorkflowInstallName_Object = MibTableColumn
cvaWorkflowInstallName = _CvaWorkflowInstallName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 1, 1, 1, 2),
    _CvaWorkflowInstallName_Type()
)
cvaWorkflowInstallName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaWorkflowInstallName.setStatus("current")
if mibBuilder.loadTexts:
    cvaWorkflowInstallName.setDescription("The name of the workflow application.")


class _CvaWorkflowInstallLocator_Type(OctetString):
    """Custom type cvaWorkflowInstallLocator based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CvaWorkflowInstallLocator_Type.__name__ = "OctetString"
_CvaWorkflowInstallLocator_Object = MibTableColumn
cvaWorkflowInstallLocator = _CvaWorkflowInstallLocator_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 1, 1, 1, 3),
    _CvaWorkflowInstallLocator_Type()
)
cvaWorkflowInstallLocator.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaWorkflowInstallLocator.setStatus("current")
if mibBuilder.loadTexts:
    cvaWorkflowInstallLocator.setDescription("The extension number or CTI (Computer Telephony Integration) route point associated with the workflow application. For instance, 5000 for extension 5000.")


class _CvaWorkflowInstallScriptName_Type(SnmpAdminString):
    """Custom type cvaWorkflowInstallScriptName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CvaWorkflowInstallScriptName_Type.__name__ = "SnmpAdminString"
_CvaWorkflowInstallScriptName_Object = MibTableColumn
cvaWorkflowInstallScriptName = _CvaWorkflowInstallScriptName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 1, 1, 1, 4),
    _CvaWorkflowInstallScriptName_Type()
)
cvaWorkflowInstallScriptName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaWorkflowInstallScriptName.setStatus("current")
if mibBuilder.loadTexts:
    cvaWorkflowInstallScriptName.setDescription("The workflow application script name.")
_CvaWorkflowInstallEnable_Type = TruthValue
_CvaWorkflowInstallEnable_Object = MibTableColumn
cvaWorkflowInstallEnable = _CvaWorkflowInstallEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 1, 1, 1, 5),
    _CvaWorkflowInstallEnable_Type()
)
cvaWorkflowInstallEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaWorkflowInstallEnable.setStatus("current")
if mibBuilder.loadTexts:
    cvaWorkflowInstallEnable.setDescription("The status of the workflow application. true(1): Workflow Application is enabled false(2): Workflow Application is disabled.")
_CvaNotificationEnable_Type = TruthValue
_CvaNotificationEnable_Object = MibScalar
cvaNotificationEnable = _CvaNotificationEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 1, 3),
    _CvaNotificationEnable_Type()
)
cvaNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    cvaNotificationEnable.setDescription("To enable(1) or disable(2) generation of the following notifications: cvaModuleStart notification cvaModuleStop notification cvaModuleRunTimeFailure notification cvaProcessStart notification cvaProcessStop notification The default value is enable(1).")
_CvaModuleFailureInfo_ObjectIdentity = ObjectIdentity
cvaModuleFailureInfo = _CvaModuleFailureInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 2)
)


class _CvaAlarmSeverity_Type(Integer32):
    """Custom type cvaAlarmSeverity based on Integer32"""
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
        *(("emergency", 1),
          ("alert", 2),
          ("critical", 3),
          ("error", 4),
          ("warning", 5),
          ("notice", 6),
          ("informational", 7))
    )


_CvaAlarmSeverity_Type.__name__ = "Integer32"
_CvaAlarmSeverity_Object = MibScalar
cvaAlarmSeverity = _CvaAlarmSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 2, 1),
    _CvaAlarmSeverity_Type()
)
cvaAlarmSeverity.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cvaAlarmSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cvaAlarmSeverity.setDescription("The application alarm notification severity code. emergency: System unusable alert: Immediate response needed critical: Critical condition error: Error condition warning: Warning condition notice: Normal but significant condition informational: Informational situation.")


class _CvaModuleName_Type(DisplayString):
    """Custom type cvaModuleName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CvaModuleName_Type.__name__ = "DisplayString"
_CvaModuleName_Object = MibScalar
cvaModuleName = _CvaModuleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 2, 2),
    _CvaModuleName_Type()
)
cvaModuleName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cvaModuleName.setStatus("current")
if mibBuilder.loadTexts:
    cvaModuleName.setDescription("The application module or subsystem name.")
_CvaProcessId_Type = Unsigned32
_CvaProcessId_Object = MibScalar
cvaProcessId = _CvaProcessId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 2, 3),
    _CvaProcessId_Type()
)
cvaProcessId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cvaProcessId.setStatus("current")
if mibBuilder.loadTexts:
    cvaProcessId.setDescription("A unique value for each of the process running on the host. Wherever possible, this should be the system's native, unique Identification number (process id).")


class _CvaModuleFailureName_Type(DisplayString):
    """Custom type cvaModuleFailureName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CvaModuleFailureName_Type.__name__ = "DisplayString"
_CvaModuleFailureName_Object = MibScalar
cvaModuleFailureName = _CvaModuleFailureName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 2, 4),
    _CvaModuleFailureName_Type()
)
cvaModuleFailureName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cvaModuleFailureName.setStatus("current")
if mibBuilder.loadTexts:
    cvaModuleFailureName.setDescription("The application module name which causes the failure.")


class _CvaModuleFailureCause_Type(Integer32):
    """Custom type cvaModuleFailureCause based on Integer32"""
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
        *(("other", 1),
          ("gracefulShutDown", 2),
          ("heartBeatFailure", 3),
          ("initFailure", 4),
          ("outOfResource", 5),
          ("partialFailure", 6))
    )


_CvaModuleFailureCause_Type.__name__ = "Integer32"
_CvaModuleFailureCause_Object = MibScalar
cvaModuleFailureCause = _CvaModuleFailureCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 2, 5),
    _CvaModuleFailureCause_Type()
)
cvaModuleFailureCause.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cvaModuleFailureCause.setStatus("current")
if mibBuilder.loadTexts:
    cvaModuleFailureCause.setDescription("The application module failure cause code. This is used by cvaModuleStop to indicate reason of module stop if known. other: Other unspecified failure cause gracefulShutDown: Module is gracefully shut down heartBeatStopped: Module heart beat stopped is detected initFailure: Module is failed during initialization outOfResource: Module is failed due to out of resource partialFailure: Module partially failure is detected.")


class _CvaModuleFailureMessage_Type(DisplayString):
    """Custom type cvaModuleFailureMessage based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CvaModuleFailureMessage_Type.__name__ = "DisplayString"
_CvaModuleFailureMessage_Object = MibScalar
cvaModuleFailureMessage = _CvaModuleFailureMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 2, 6),
    _CvaModuleFailureMessage_Type()
)
cvaModuleFailureMessage.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cvaModuleFailureMessage.setStatus("current")
if mibBuilder.loadTexts:
    cvaModuleFailureMessage.setDescription("The application module failure message.")


class _CvaModuleRunTimeFailureCause_Type(Integer32):
    """Custom type cvaModuleRunTimeFailureCause based on Integer32"""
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
              11,
              12,
              13,
              14,
              15,
              16)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("readAccessFailure", 2),
          ("writeAccessFailure", 3),
          ("createFailure", 4),
          ("deleteFailure", 5),
          ("updateFailure", 6),
          ("initFailure", 7),
          ("loadFailure", 8),
          ("outOfResource", 9),
          ("callProcessFailure", 10),
          ("registrationFailure", 11),
          ("deRegistrationFailure", 12),
          ("connectionFailure", 13),
          ("disconnectionFailure", 14),
          ("unknownTarget", 15),
          ("unReacheableTarget", 16))
    )


_CvaModuleRunTimeFailureCause_Type.__name__ = "Integer32"
_CvaModuleRunTimeFailureCause_Object = MibScalar
cvaModuleRunTimeFailureCause = _CvaModuleRunTimeFailureCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 1, 2, 7),
    _CvaModuleRunTimeFailureCause_Type()
)
cvaModuleRunTimeFailureCause.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cvaModuleRunTimeFailureCause.setStatus("current")
if mibBuilder.loadTexts:
    cvaModuleRunTimeFailureCause.setDescription("The application module run-time failure cause code. other: Other or unspecified failure readAccessFailure: Read Access failure writeAccessFailure: Write Access failure createFailure: Resource Creation failure deleteFailure: Resource Deletion failure updateFailure: Update failure initFailure: Initialization failure loadFailure: Resource Load failure outOfResource: Out of Resource callProcessFailure: Call Processing failure registrationFailure: Registration failure deRegistrationFailure: De-Registration failure connectionFailure: Connection failure disconnectionFailure: Desconnection failure unknownTarget: Unknown Target/destination unReacheableTarget: UnReacheable Target/destination")
_CiscoVoiceAppsMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoVoiceAppsMIBNotificationPrefix = _CiscoVoiceAppsMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 2)
)
_CiscoVoiceAppsMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoVoiceAppsMIBNotifications = _CiscoVoiceAppsMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 2, 0)
)
_CiscoVoiceAppsMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVoiceAppsMIBConformance = _CiscoVoiceAppsMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 3)
)
_CiscoVoiceAppsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVoiceAppsMIBCompliances = _CiscoVoiceAppsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 3, 1)
)
_CiscoVoiceAppsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVoiceAppsMIBGroups = _CiscoVoiceAppsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 3, 2)
)

# Managed Objects groups

cvaModuleInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 3, 2, 1)
)
cvaModuleInfoGroup.setObjects(
      *(("CISCO-VOICE-APPS-MIB", "cvaWorkflowInstallName"),
        ("CISCO-VOICE-APPS-MIB", "cvaWorkflowInstallLocator"),
        ("CISCO-VOICE-APPS-MIB", "cvaWorkflowInstallScriptName"),
        ("CISCO-VOICE-APPS-MIB", "cvaWorkflowInstallEnable"),
        ("CISCO-VOICE-APPS-MIB", "cvaNotificationEnable"))
)
if mibBuilder.loadTexts:
    cvaModuleInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvaModuleInfoGroup.setDescription("A collection of objects which provide info about the application. It comprises of all the modules and servers associated with the application.")

cvaNotificationInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 3, 2, 2)
)
cvaNotificationInfoGroup.setObjects(
      *(("CISCO-VOICE-APPS-MIB", "cvaAlarmSeverity"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleName"),
        ("CISCO-VOICE-APPS-MIB", "cvaProcessId"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleFailureName"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleFailureCause"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleFailureMessage"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleRunTimeFailureCause"))
)
if mibBuilder.loadTexts:
    cvaNotificationInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvaNotificationInfoGroup.setDescription("A collection of notification objects which provide info about the application notification.")


# Notification objects

cvaModuleStart = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 2, 0, 1)
)
cvaModuleStart.setObjects(
      *(("CISCO-VOICE-APPS-MIB", "cvaAlarmSeverity"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleName"))
)
if mibBuilder.loadTexts:
    cvaModuleStart.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvaModuleStart.setDescription("A cvaModuleStart notification signifies that an application module or subsystem has successfully started and transitioned into in-service state. This notification is working in conjunction with the cvaModuleStop notification to notify the start and stop status of a particular application module.")

cvaModuleStop = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 2, 0, 2)
)
cvaModuleStop.setObjects(
      *(("CISCO-VOICE-APPS-MIB", "cvaAlarmSeverity"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleName"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleFailureCause"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleFailureName"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleFailureMessage"))
)
if mibBuilder.loadTexts:
    cvaModuleStop.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvaModuleStop.setDescription("A cvaModuleStop notification signifies that an application module or subsystem has stopped. This notification is working in conjunction with the cvaModuleStart notification to notify the start and stop status of a particular application module. If failure cause is known then it will be specified in the cvaModuleFailureCause variable. Additional failure information associated with cvaModuleFailureCause can be specified in the cvaModuleFailureCauseMessage.")

cvaModuleRunTimeFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 2, 0, 3)
)
cvaModuleRunTimeFailure.setObjects(
      *(("CISCO-VOICE-APPS-MIB", "cvaAlarmSeverity"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleName"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleRunTimeFailureCause"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleFailureName"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleFailureMessage"))
)
if mibBuilder.loadTexts:
    cvaModuleRunTimeFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvaModuleRunTimeFailure.setDescription("A cvaModuleRunTimeFailure notification signifies that a run time failure has occurred. If failure cause is known then it will be specified in the cvaModuleRunTimeFailureCause variable. Additional failure information associated with cvaModuleRunTimeFailureCause can be specified in the cvaModuleFailureCauseMessage.")

cvaProcessStart = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 2, 0, 4)
)
cvaProcessStart.setObjects(
      *(("CISCO-VOICE-APPS-MIB", "cvaAlarmSeverity"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleName"),
        ("CISCO-VOICE-APPS-MIB", "cvaProcessId"))
)
if mibBuilder.loadTexts:
    cvaProcessStart.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvaProcessStart.setDescription("A cvaProcessStart notification signifies that a process has just started. This notification is intended to work in conjunction with the caProcessStop notification to notify the start and stop status of a particular process.")

cvaProcessStop = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 2, 0, 5)
)
cvaProcessStop.setObjects(
      *(("CISCO-VOICE-APPS-MIB", "cvaAlarmSeverity"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleName"),
        ("CISCO-VOICE-APPS-MIB", "cvaProcessId"))
)
if mibBuilder.loadTexts:
    cvaProcessStop.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvaProcessStop.setDescription("A cvaProcessStop notification signifies that a process has just stopped. This notification is intended to work in conjunction with the cvaProcessStart notification to notify the start and stop status of a particular process.")


# Notifications groups

cvaNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 3, 2, 3)
)
cvaNotificationGroup.setObjects(
      *(("CISCO-VOICE-APPS-MIB", "cvaModuleStart"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleStop"),
        ("CISCO-VOICE-APPS-MIB", "cvaModuleRunTimeFailure"),
        ("CISCO-VOICE-APPS-MIB", "cvaProcessStart"),
        ("CISCO-VOICE-APPS-MIB", "cvaProcessStop"))
)
if mibBuilder.loadTexts:
    cvaNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvaNotificationGroup.setDescription("A collection of notifications.")


# Agent capabilities


# Module compliance

ciscoVoiceAppsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 190, 3, 1, 1)
)
ciscoVoiceAppsMIBCompliance.setObjects(
      *(("CISCO-VOICE-APPS-MIB", "cvaModuleInfoGroup"),
        ("CISCO-VOICE-APPS-MIB", "cvaNotificationInfoGroup"),
        ("CISCO-VOICE-APPS-MIB", "cvaNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoVoiceAppsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVoiceAppsMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO APPLICATION MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VOICE-APPS-MIB",
    **{"ciscoVoiceAppsMIB": ciscoVoiceAppsMIB,
       "ciscoVoiceAppsMIBObjects": ciscoVoiceAppsMIBObjects,
       "cvaGeneralInfo": cvaGeneralInfo,
       "cvaWorkflowInstallTable": cvaWorkflowInstallTable,
       "cvaWorkflowInstallEntry": cvaWorkflowInstallEntry,
       "cvaWorkflowInstallIndex": cvaWorkflowInstallIndex,
       "cvaWorkflowInstallName": cvaWorkflowInstallName,
       "cvaWorkflowInstallLocator": cvaWorkflowInstallLocator,
       "cvaWorkflowInstallScriptName": cvaWorkflowInstallScriptName,
       "cvaWorkflowInstallEnable": cvaWorkflowInstallEnable,
       "cvaNotificationEnable": cvaNotificationEnable,
       "cvaModuleFailureInfo": cvaModuleFailureInfo,
       "cvaAlarmSeverity": cvaAlarmSeverity,
       "cvaModuleName": cvaModuleName,
       "cvaProcessId": cvaProcessId,
       "cvaModuleFailureName": cvaModuleFailureName,
       "cvaModuleFailureCause": cvaModuleFailureCause,
       "cvaModuleFailureMessage": cvaModuleFailureMessage,
       "cvaModuleRunTimeFailureCause": cvaModuleRunTimeFailureCause,
       "ciscoVoiceAppsMIBNotificationPrefix": ciscoVoiceAppsMIBNotificationPrefix,
       "ciscoVoiceAppsMIBNotifications": ciscoVoiceAppsMIBNotifications,
       "cvaModuleStart": cvaModuleStart,
       "cvaModuleStop": cvaModuleStop,
       "cvaModuleRunTimeFailure": cvaModuleRunTimeFailure,
       "cvaProcessStart": cvaProcessStart,
       "cvaProcessStop": cvaProcessStop,
       "ciscoVoiceAppsMIBConformance": ciscoVoiceAppsMIBConformance,
       "ciscoVoiceAppsMIBCompliances": ciscoVoiceAppsMIBCompliances,
       "ciscoVoiceAppsMIBCompliance": ciscoVoiceAppsMIBCompliance,
       "ciscoVoiceAppsMIBGroups": ciscoVoiceAppsMIBGroups,
       "cvaModuleInfoGroup": cvaModuleInfoGroup,
       "cvaNotificationInfoGroup": cvaNotificationInfoGroup,
       "cvaNotificationGroup": cvaNotificationGroup}
)
