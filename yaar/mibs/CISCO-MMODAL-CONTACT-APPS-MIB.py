# SNMP MIB module (CISCO-MMODAL-CONTACT-APPS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MMODAL-CONTACT-APPS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:51:21 2026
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

(CiscoURLString,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoURLString")

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

(InetAddress,
 InetAddressDNS,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressDNS",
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
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoMmodalContactAppsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 664)
)
if mibBuilder.loadTexts:
    ciscoMmodalContactAppsMIB.setRevisions(
        ("2008-07-07 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMmodalContactAppsMIB.setLastUpdated("200807070000Z")
if mibBuilder.loadTexts:
    ciscoMmodalContactAppsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMmodalContactAppsMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cuea@cisco.com")
if mibBuilder.loadTexts:
    ciscoMmodalContactAppsMIB.setDescription("The Cisco Unified Multi-Modal Contact Applications (MMCA) platform is a highly scalable, modular, extensible, open and secure platform for providing contact center applications. The Cisco Unified Expert Advisor (CUEA) is implemented on this platform. The Cisco Unified Expert Advisor application is deployed on multiple devices that form a cluster, where each device could be classified as 'Runtime' or 'Reporting'. Each device hosts a set of services and each service performs a specific task. Not all services will be running on every device. The CISCO-MMODAL-CONTACT-APPS-MIB defines the instrumentation of the services present in the Cisco Unified Expert Advisor. The MIB mainly consists of the run-time statistics of each service and also defines a Notification format. It also defines various groups of objects that are not specific to a service. DEFINITION OF TERMS AND ACRONYMS ACD Automatic Call Distributor ACMI Advanced Contact Management Interface. The interface used by the ICM to talk to generic peripherals. Also known as GED-188 Agent An Agent, also known as Expert Advisor, is a person in the enterprise who is capable of handling calls from CUEA AQ Assignment Queue Assignment Queue Assignment Queues allow Cisco Unified ICM to route call requests to groups of expert advisors. Various experts may qualify for various assignment queues based on the assignment queue membership rules, and they then log in or out of, as well as change their availability with respect to those assignment queues. An expert advisor who is available on a given assignment queue is able to be considered by the Work Assigner to receive calls according to the assignment queue's selection strategy. Attribute Definition Attributes Definitions are used by assignment queues and expert advisors. Attributes are defined by CUEA administrators and assigned to assignment queues and expert advisors. Expert advisors are routed call requests if the expert advisor's skills and attributes match those of the Assignment Queue. B2BUA Back to back user agent CM Contact Manager Contact A Contact is the internal object that represents an internal call. The Contact is created when the call arrives at CUEA, and does not terminate until the caller disconnects CTI Computer Telephony Integration CTI-OS Computer Telephony Integration - Object Server CUEA Cisco Unified Expert Advisor CUCM Cisco Unified Communications manager CUPS Cisco Unified Presence server CVP Customer Voice Portal DNIS Dialed Number Identification service ERS Enterprise Routing Services. The ERS Peripheral Gateway is a generic interface for the ICM to connect to an ACD. It exposes the ACMI protocol GED188 The ICM CTI Server/Client interface specification ICM Intelligent Contact Management ICMGW Intelligent Contact Management Gateway ICMPG ICM Peripheral Gateway IM Instant Messaging JVM Java Virtual Machine MMCA Multi Modal Contact Applications MPA Media Platform adapter MPI Media Platform Interface PG Peripheral Gateway. The Peripheral Gateway is how the ICM talks to any ACD. PIM Peripheral Information Manager. The PIM is a component of the ICM Peripheral Gateway that handles the ACD specific communication. RA Reporting Adapter RDA Resource Desktop adapter RDI Resource desktop interface RM Resource Manager RS Reporting subsystem Selection Strategy The strategy by which the Work Assigner should assign Expert Advisors to contacts. SIP Session Initiation Protocol Skills Skills are classifications for expert advisor abilities, general knowledge, and expertise. Skills may be defined by Expert Advisor administrators, and then assigned to individual experts. An expert may have multiple skills, and a competency level from 1 to 100 in each. SIMPLE SIP for Instant Messaging and Presence Leveraging Extensions WA Work Assigner.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CmmcaIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "An arbitrary value which uniquely identifies a service. The value should be a small positive integer; index values for different services are not necessarily contiguous."


class CmmcaServiceType(TextualConvention, Integer32):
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
        *(("cm", 1),
          ("rm", 2),
          ("wa", 3),
          ("mpa", 4),
          ("bre", 5),
          ("icmgw", 6),
          ("rda", 7),
          ("ra", 8),
          ("rs", 9))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used to identify the type of service. The Cisco Unified Expert Advisor includes one or but probably multiple, of the following services. 'cm': Contact Manager: The Contact manager service is responsible for the handling of call requests and maintaining contact state. CM uses BRE to help direct call flow decision making. The major services that the CM interfaces with are the Work Assigner (WA), Media Platform Interface (MPA), Knowledge Broker (KB), the ICM Gateway (GW), and Business Rules Execution Engine (BRE). 'rm': Resource Manager: The Resource Manager (RM) is responsible for maintaining the state of assignable resources, e.g. agents. The RM interfaces to the Work Assigner, Media Platform Interface, Resource Desktop Adapter and Business Rules Engine. 'wa': Work assigner: The Work Asssigner is responsible for matching Contacts that need Resources with Resources that need Contacts. 'mpa': Media Platform Adapter: The Media Platform Adapter is a generic interface to various switching and call control platforms. Removes inconsistencies and normalizes messages before sending them. It is an SIP Back to Back user Agent, providing basic third party call control and end point functions to its clients(RM,CM,RDA). 'bre': Business Rules Engine: The BRE allows customers to define how the system will behave and then execute scripts or business rules at runtime. 'icmgw': ICM Gateway : The ICM Gateway talks to the ERS PG of ICM over the GED-188 (ACMI) protocol. It sends agent state information to the ICM so that the ICM knows whether or not to route calls. 'rda': Resource Desktop Adapter: This service is used by RM to communicate to the user interface of the Resource(Agent). It provides a normalized interface (RDI) to the RM that removes differences between communicating to different types of desktops or Resources viz;CTI-OS, Presence, WebBased desktops or Traditional/occasional agents. 'ra': Reporting Adapter: RAs listen to event streams that are produced by runtime components. They then take those events, convert them as appropriate (for example, converting them to a particular version of a schema or applying a security policy of what data can be sent to the reporting database) and then send a new message to the Cisco MMCA Reporting Subsystem. 'rs': Reporting Subsystem: The RS is responsible for writing data into the reporting database. It receives messages from various Reporting Adapters and converts them into db writes."


class CmmcaServiceStatus(TextualConvention, Integer32):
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
        *(("disabled", 1),
          ("starting", 2),
          ("inService", 3),
          ("inServiceWarning", 4),
          ("inServiceCritical", 5),
          ("partialService", 6),
          ("outOfService", 7),
          ("stopping", 8),
          ("stopped", 9),
          ("unknown", 10))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used to identify the run status of a Cisco Unified Expert Advisor service. The value shown is the result of evaluating the current run status of each of the individual elements associated with the service. 'disabled' The service has not yet begun to start up. 'starting' The service is in initialization procedure, configuring and licensing, not accepting connections yet. 'inService' The service is up and running optimally, accepting connections at full QoS (if applicable). 'inServiceWarning' The service is running sub-optimally, possibly due to poor QoS or a threshold reached; see transition reason for explanation. 'inServiceCritical' The service is running but very near to failure, similar to 'inServiceWarning' but much more dire. 'partialService' The service is no longer accepting new calls but finishes processing active calls (may be due to a loss of a dependency/ connectivity, or a shutdown request). 'outOfService' The service is no longer accepting new calls and is down for some reason. It can still be brought in service. 'stopping' The service no longer accepts new connections, lets current connections terminate gracefully. 'stopped' The service has shut down and is not processing any more calls. The process itself is terminating (doing memory cleanup, saving settings, shutting down threads, etc.). 'unknown' The status of the mmca service is unknown to the SNMP agent either because the link between the agent and the application has been broken or the agent is in the midst of refreshing service status. (A refresh typically occurs after an agent restart due to configuration changes)."


class CmmcaNextNodeStatus(TextualConvention, Integer32):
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
        *(("unknown", 1),
          ("available", 2),
          ("unavailable", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used to identify the link status of a neighbouring node with a CUEA Device. 'unknown' The status of the link is unknown to the SNMP agent either because the link between the agent and the application has been broken or the agent is in the midst of refreshing link status. (A refresh typically occurs after an agent restart due to configuration changes.) 'available' The connection between the neighbouring node and CUEA device is up and available. 'unavailable' The connection between the neighbouring node and CUEA device is down and unavailable."


class CmmcaConditionStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("conditionWarn", 1),
          ("conditionCritical", 2))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used to specify the severity of a specific system condition raised by CUEA or services in it. CUEA can run with certain system conditions raised. The overall system condition status of the application is specified by CmmcaSystemConditionStatus. conditionWarn(1) : This severity level indicates a warning that something is not right, however the application is still functioning, but the condition may be indicative of problem that may become more serious later. conditionCritical(2): This serverity indicates a condition where the application is not functioning properly."


class CmmcaSystemConditionStatus(TextualConvention, Integer32):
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
        *(("statusNormal", 1),
          ("statusWarning", 2),
          ("statusCritical", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used to specify the overall System Condition status of CUEA application. CUEA application can run with certain conditions raised with severity specified by CmmcaConditionStatus. statusNormal(1) : No Conditions have been raised, everything is working as intended. This condition can be considered as 'Green' status, where everything is working as normal. statusWarning(2): The application is currently operating, however at least one condition with CmmcaConditionStatus : conditionWarn(1) severity has been raised but no condition with CmmcaConditionStatus : conditionCritical(2) severity has been raised. This status can be considered 'Yellow' where the application or service is operating, however some condition has been detected that could become more serious later (low memory, disk space a problem, can't connect to other members of a cluster, etc.) statusCritical(3): The application or service is not functioning as intended. One or more conditions with CmmcaConditionStatus : conditionCritical(2) severity have been raised. This status can be considered 'Red' where the application or service is not functioning as designed. There is some problem such as not being able to connect to ICM or CUPS or the message bus."


class CmmcaSeverityLevel(TextualConvention, Integer32):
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
        *(("emergency", 1),
          ("alert", 2),
          ("critical", 3),
          ("error", 4),
          ("warning", 5),
          ("notice", 6),
          ("informational", 7),
          ("debug", 8))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used to specify the severity level of an event. The severity levels are 'emergency': This severity level event indicates that a devastating failure has occurred; the system or service is unusable. Immediate operator intervention is required. 'alert': This severity level event indicates that a devastating failure is imminent that will render the system unusable. Immediate operator attention is necessary. 'critical': This severity level event indicates that a service impacting failure is likely to occur soon; an error has occurred that was not appropriately handled by the system. Operator attention is needed as soon as possible. 'error': This severity level event indicates that the system has experienced a temporary impairment or an error that was appropriately handled by the system. 'warning': This severity level event may be a precursor to an error occurrence. An operator should review the event soon to determine if action is needed. 'notice': This severity level event contains health or operational state information that may be pertinent to the health of the system but does not require the attention of the administrator at this time. 'informational': This severity level event contains interesting system-level information that is valuable to an administrator, however, the event itself does not indicate a failure or impairment condition. 'debug': This severity level event provides supplemental information that may be beneficial toward diagnosing or resolving a problem but does not in itself provide operational health status."


# MIB Managed Objects in the order of their OIDs

_CiscoMmodalContactAppsMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoMmodalContactAppsMIBNotifs = _CiscoMmodalContactAppsMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 0)
)
_CiscoMmodalContactAppsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoMmodalContactAppsMIBObjects = _CiscoMmodalContactAppsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1)
)
_CmmcaGeneralInfo_ObjectIdentity = ObjectIdentity
cmmcaGeneralInfo = _CmmcaGeneralInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1)
)
_CmmcaServerName_Type = InetAddressDNS
_CmmcaServerName_Object = MibScalar
cmmcaServerName = _CmmcaServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 1),
    _CmmcaServerName_Type()
)
cmmcaServerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaServerName.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaServerName.setDescription("The server name object is the fully-qualified domain name of the the server.")
_CmmcaDescription_Type = SnmpAdminString
_CmmcaDescription_Object = MibScalar
cmmcaDescription = _CmmcaDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 2),
    _CmmcaDescription_Type()
)
cmmcaDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaDescription.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaDescription.setDescription("The description object holds a textual description of the software installed on this server. This is typically the full name of the application.")
_CmmcaVersion_Type = SnmpAdminString
_CmmcaVersion_Object = MibScalar
cmmcaVersion = _CmmcaVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 3),
    _CmmcaVersion_Type()
)
cmmcaVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaVersion.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaVersion.setDescription("The version object identifies the version number of the Cisco Unified Expert Advisor software installed on this server.")
_CmmcaStartTime_Type = DateAndTime
_CmmcaStartTime_Object = MibScalar
cmmcaStartTime = _CmmcaStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 4),
    _CmmcaStartTime_Type()
)
cmmcaStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaStartTime.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaStartTime.setDescription("The start time object is the date and time that the CUEA application was started on this server.")
_CmmcaTimeZoneName_Type = SnmpAdminString
_CmmcaTimeZoneName_Object = MibScalar
cmmcaTimeZoneName = _CmmcaTimeZoneName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 5),
    _CmmcaTimeZoneName_Type()
)
cmmcaTimeZoneName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaTimeZoneName.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaTimeZoneName.setDescription("The time zone name object specifies the name of the time zone where the server is physically located.")


class _CmmcaTimeZoneOffsetHours_Type(Integer32):
    """Custom type cmmcaTimeZoneOffsetHours based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-12, 12),
    )


_CmmcaTimeZoneOffsetHours_Type.__name__ = "Integer32"
_CmmcaTimeZoneOffsetHours_Object = MibScalar
cmmcaTimeZoneOffsetHours = _CmmcaTimeZoneOffsetHours_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 6),
    _CmmcaTimeZoneOffsetHours_Type()
)
cmmcaTimeZoneOffsetHours.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaTimeZoneOffsetHours.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaTimeZoneOffsetHours.setUnits("hours")
if mibBuilder.loadTexts:
    cmmcaTimeZoneOffsetHours.setDescription("The time zone offset hours object represents the number of hours that the local time, in the time zone where the server is physically located, differs from Greenwich Mean Time (GMT).")


class _CmmcaTimeZoneOffsetMinutes_Type(Integer32):
    """Custom type cmmcaTimeZoneOffsetMinutes based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-59, 59),
    )


_CmmcaTimeZoneOffsetMinutes_Type.__name__ = "Integer32"
_CmmcaTimeZoneOffsetMinutes_Object = MibScalar
cmmcaTimeZoneOffsetMinutes = _CmmcaTimeZoneOffsetMinutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 7),
    _CmmcaTimeZoneOffsetMinutes_Type()
)
cmmcaTimeZoneOffsetMinutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaTimeZoneOffsetMinutes.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaTimeZoneOffsetMinutes.setUnits("minutes")
if mibBuilder.loadTexts:
    cmmcaTimeZoneOffsetMinutes.setDescription("The time zone offset minutes object represents the number of minutes that the local time, in the time zone where the CUEA server is physically located, differs from Greenwich Mean Time (GMT). This object is combined with cmmcaTimeZoneOffsetHours object to represent the local time zone's total offset from GMT.")
_CmmcaOpsConsoleURL_Type = CiscoURLString
_CmmcaOpsConsoleURL_Object = MibScalar
cmmcaOpsConsoleURL = _CmmcaOpsConsoleURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 8),
    _CmmcaOpsConsoleURL_Type()
)
cmmcaOpsConsoleURL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaOpsConsoleURL.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaOpsConsoleURL.setDescription("This object holds the URL for the CUEA operations Console web server. The operations console offers a web-based, centralized interface for mapping and summarizing the solution network configuration, setting and displaying configuration information on a batch or per-Device basis and storing local copies of those configurations. Other functions include troubleshooting, health monitoring and direct administration. This object offers a web navigation point from the management station (assuming a web interface) to quickly access the Operations Console web server.")


class _CmmcaLocalDeviceType_Type(Integer32):
    """Custom type cmmcaLocalDeviceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("runtime", 1),
          ("reporting", 2),
          ("other", 3))
    )


_CmmcaLocalDeviceType_Type.__name__ = "Integer32"
_CmmcaLocalDeviceType_Object = MibScalar
cmmcaLocalDeviceType = _CmmcaLocalDeviceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 9),
    _CmmcaLocalDeviceType_Type()
)
cmmcaLocalDeviceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaLocalDeviceType.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaLocalDeviceType.setDescription("This Object defines the type of device. Expert Advisor devices are typically classified into runtime or reporting. runtime : A runtime device typically has multiple services of types such as ContactManager(cm), ResourceManager(rm), WorkAssigner(wa), ICM Gateway(icmgw), Resource Desktop Adapter(rda), Reporting Adapter(ra) to process incoming calls and communicate the information to reporting device over a message bus. reporting : A reporting device typically has Reporting Subsystem(rs) services. It communicates with runtime device over a message bus, receives call processing information and stores them in a database. other : This device is neither runtime or reporting.")


class _CmmcaEnableNotifications_Type(TruthValue):
    """Custom type cmmcaEnableNotifications based on TruthValue"""
    defaultValue = 1


_CmmcaEnableNotifications_Type.__name__ = "TruthValue"
_CmmcaEnableNotifications_Object = MibScalar
cmmcaEnableNotifications = _CmmcaEnableNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 10),
    _CmmcaEnableNotifications_Type()
)
cmmcaEnableNotifications.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmmcaEnableNotifications.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEnableNotifications.setDescription("This object allows the management station to disable and alternatively enable outbound notifications. By default, notifications are enabled.")
_CmmcaSystemConditionStatus_Type = CmmcaSystemConditionStatus
_CmmcaSystemConditionStatus_Object = MibScalar
cmmcaSystemConditionStatus = _CmmcaSystemConditionStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 11),
    _CmmcaSystemConditionStatus_Type()
)
cmmcaSystemConditionStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaSystemConditionStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaSystemConditionStatus.setDescription("This object provides an overall summary of the System Conditions. It specifies if health of the application is statusNormal (green), statusWarn (yellow) or statusCritical(red). A management station can use this status along with specific conditions raised, that are in the cmmcaSystemConditionTable to learn about the health of application.")
_CmmcaSystemStatus_Type = CmmcaServiceStatus
_CmmcaSystemStatus_Object = MibScalar
cmmcaSystemStatus = _CmmcaSystemStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 12),
    _CmmcaSystemStatus_Type()
)
cmmcaSystemStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaSystemStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaSystemStatus.setDescription("The SystemStatus object is the last known status of the application. It summarizes the overall status of the application. It can have the following values 'inService' The service is up and running optimally, accepting connections at full QoS (if applicable). 'partialService' The service is no longer accepting new calls but finishes processing active calls (may be due to a loss of a dependency/ connectivity, or a shutdown request). 'stopped' The service has shut down and is not processing any more calls. The process itself is terminating (doing memory cleanup, saving settings, shutting down threads, etc.).")
_CmmcaClusterInfoTable_Object = MibTable
cmmcaClusterInfoTable = _CmmcaClusterInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 13)
)
if mibBuilder.loadTexts:
    cmmcaClusterInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaClusterInfoTable.setDescription("CUEA can consist of multiple devices that form a cluster. This table gives the information related to the CUEA Cluster. Each entry denotes a Device within the Cluster.")
_CmmcaClusterInfoEntry_Object = MibTableRow
cmmcaClusterInfoEntry = _CmmcaClusterInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 13, 1)
)
cmmcaClusterInfoEntry.setIndexNames(
    (0, "CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaDeviceIndex"),
)
if mibBuilder.loadTexts:
    cmmcaClusterInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaClusterInfoEntry.setDescription("This Entry represents a row in the cluster Table. Every row has information related to a Device such as hostname, IP address etc. An entry is created when a device is added to the CUEA cluster during installation and this information is subsequently picked up by the Expert Advisor SNMP Agent.")


class _CmmcaDeviceIndex_Type(Integer32):
    """Custom type cmmcaDeviceIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CmmcaDeviceIndex_Type.__name__ = "Integer32"
_CmmcaDeviceIndex_Object = MibTableColumn
cmmcaDeviceIndex = _CmmcaDeviceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 13, 1, 1),
    _CmmcaDeviceIndex_Type()
)
cmmcaDeviceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmmcaDeviceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaDeviceIndex.setDescription("An arbitrary integer, selected by the local Device, which uniquely identifies a Device within the cluster.")
_CmmcaDeviceName_Type = SnmpAdminString
_CmmcaDeviceName_Object = MibTableColumn
cmmcaDeviceName = _CmmcaDeviceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 13, 1, 2),
    _CmmcaDeviceName_Type()
)
cmmcaDeviceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaDeviceName.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaDeviceName.setDescription("The Host name of the Device in the Cluster.")
_CmmcaDeviceDescription_Type = SnmpAdminString
_CmmcaDeviceDescription_Object = MibTableColumn
cmmcaDeviceDescription = _CmmcaDeviceDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 13, 1, 3),
    _CmmcaDeviceDescription_Type()
)
cmmcaDeviceDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaDeviceDescription.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaDeviceDescription.setDescription("The description for the device which can include additional information regarding the device.")


class _CmmcaDeviceType_Type(Integer32):
    """Custom type cmmcaDeviceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("runtime", 1),
          ("reporting", 2),
          ("unknown", 3))
    )


_CmmcaDeviceType_Type.__name__ = "Integer32"
_CmmcaDeviceType_Object = MibTableColumn
cmmcaDeviceType = _CmmcaDeviceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 13, 1, 4),
    _CmmcaDeviceType_Type()
)
cmmcaDeviceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaDeviceType.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaDeviceType.setDescription("The Device type. runtime(1) : The device is a runtime device. reporting(2): The device is a reporting server device. unknown(3) : The type of the remote device is not known.")


class _CmmcaDeviceStatus_Type(Integer32):
    """Custom type cmmcaDeviceStatus based on Integer32"""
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
          ("local", 2),
          ("remoteup", 3),
          ("remotedown", 4))
    )


_CmmcaDeviceStatus_Type.__name__ = "Integer32"
_CmmcaDeviceStatus_Object = MibTableColumn
cmmcaDeviceStatus = _CmmcaDeviceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 13, 1, 5),
    _CmmcaDeviceStatus_Type()
)
cmmcaDeviceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaDeviceStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaDeviceStatus.setDescription("The current status of the remote Device as viewed by this device. A remote device is up if the local device can communicate with it. unknown(1) : Current status of the remote device is Unknown, local (2) : This is the local device in the table, remote-up(3) : The local device is running and is able to communicate with the remote device. remote-down(4): The local device is running but it is unable to communicate with the remote Device.")
_CmmcaDeviceInetAddressType_Type = InetAddressType
_CmmcaDeviceInetAddressType_Object = MibTableColumn
cmmcaDeviceInetAddressType = _CmmcaDeviceInetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 13, 1, 6),
    _CmmcaDeviceInetAddressType_Type()
)
cmmcaDeviceInetAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaDeviceInetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaDeviceInetAddressType.setDescription("This object identifies the IP address type of the remote device.")
_CmmcaDeviceInetAddress_Type = InetAddress
_CmmcaDeviceInetAddress_Object = MibTableColumn
cmmcaDeviceInetAddress = _CmmcaDeviceInetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 13, 1, 7),
    _CmmcaDeviceInetAddress_Type()
)
cmmcaDeviceInetAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaDeviceInetAddress.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaDeviceInetAddress.setDescription("This object identifies ip address of the remote device. The type of address for this is identified by InetAddressType.")
_CmmcaClusterId_Type = SnmpAdminString
_CmmcaClusterId_Object = MibTableColumn
cmmcaClusterId = _CmmcaClusterId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 13, 1, 8),
    _CmmcaClusterId_Type()
)
cmmcaClusterId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaClusterId.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaClusterId.setDescription("The unique ID of the Cluster to which this device belongs. At any point in time, the Cluster Id helps in associating a device to any given Cluster.")
_CmmcaNextNodeTable_Object = MibTable
cmmcaNextNodeTable = _CmmcaNextNodeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 14)
)
if mibBuilder.loadTexts:
    cmmcaNextNodeTable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaNextNodeTable.setDescription("This table gives the information related to the neighbouring nodes that are connected to the device. Each entry denotes a node connected to the device.")
_CmmcaNextNodeEntry_Object = MibTableRow
cmmcaNextNodeEntry = _CmmcaNextNodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 14, 1)
)
cmmcaNextNodeEntry.setIndexNames(
    (0, "CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaNextNodeIndex"),
)
if mibBuilder.loadTexts:
    cmmcaNextNodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaNextNodeEntry.setDescription("This Entry represents a row in the next node Table. Every row has information related to a neighbouring device such as host name, IP address, device type etc. An entry is created when neighbouring devices such as CUPS or ICMGW are configured with the CUEA devices by the Expert Advisor administrators using the Operations Console located at cmmcaOpsConsoleURL.")


class _CmmcaNextNodeIndex_Type(Integer32):
    """Custom type cmmcaNextNodeIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CmmcaNextNodeIndex_Type.__name__ = "Integer32"
_CmmcaNextNodeIndex_Object = MibTableColumn
cmmcaNextNodeIndex = _CmmcaNextNodeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 14, 1, 1),
    _CmmcaNextNodeIndex_Type()
)
cmmcaNextNodeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmmcaNextNodeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaNextNodeIndex.setDescription("An arbitrary integer, selected by the local device used to identify the neighbouring node.")
_CmmcaNextNodeName_Type = SnmpAdminString
_CmmcaNextNodeName_Object = MibTableColumn
cmmcaNextNodeName = _CmmcaNextNodeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 14, 1, 2),
    _CmmcaNextNodeName_Type()
)
cmmcaNextNodeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaNextNodeName.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaNextNodeName.setDescription("The name of the node that is connected to the device.")
_CmmcaNextNodeType_Type = SnmpAdminString
_CmmcaNextNodeType_Object = MibTableColumn
cmmcaNextNodeType = _CmmcaNextNodeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 14, 1, 3),
    _CmmcaNextNodeType_Type()
)
cmmcaNextNodeType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaNextNodeType.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaNextNodeType.setDescription("A string describing the type of node that is connected to the device. This can be Unknown, ICM(PG), CUPS.")
_CmmcaNextNodeIpAddrType_Type = InetAddressType
_CmmcaNextNodeIpAddrType_Object = MibTableColumn
cmmcaNextNodeIpAddrType = _CmmcaNextNodeIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 14, 1, 4),
    _CmmcaNextNodeIpAddrType_Type()
)
cmmcaNextNodeIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaNextNodeIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaNextNodeIpAddrType.setDescription("This object identifies the IP address type of the neighbouring node connected to the device.")
_CmmcaNextNodeIpAddr_Type = InetAddress
_CmmcaNextNodeIpAddr_Object = MibTableColumn
cmmcaNextNodeIpAddr = _CmmcaNextNodeIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 14, 1, 5),
    _CmmcaNextNodeIpAddr_Type()
)
cmmcaNextNodeIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaNextNodeIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaNextNodeIpAddr.setDescription("This object identifies ip address of the neighbouring node connected to the device. The type of address for this is identified by cmmcaNextNodeIpAddrType.")
_CmmcaNextNodeStatus_Type = CmmcaNextNodeStatus
_CmmcaNextNodeStatus_Object = MibTableColumn
cmmcaNextNodeStatus = _CmmcaNextNodeStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 14, 1, 6),
    _CmmcaNextNodeStatus_Type()
)
cmmcaNextNodeStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaNextNodeStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaNextNodeStatus.setDescription("The current status of the neighbouring node connected to the device as viewed by this Device. unknown(1) : Current status of the node is Unknown, available (2) : The connection is up and available unavailable(3) : The connection is down and not available.")
_CmmcaSystemConditionTable_Object = MibTable
cmmcaSystemConditionTable = _CmmcaSystemConditionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 15)
)
if mibBuilder.loadTexts:
    cmmcaSystemConditionTable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaSystemConditionTable.setDescription("This table lists all the Raised System Conditions in the application. A service can be inService ,but could raise certain important System Conditions, which provide more information about the health of service.")
_CmmcaSystemConditionEntry_Object = MibTableRow
cmmcaSystemConditionEntry = _CmmcaSystemConditionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 15, 1)
)
cmmcaSystemConditionEntry.setIndexNames(
    (0, "CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaSystemConditionIndex"),
)
if mibBuilder.loadTexts:
    cmmcaSystemConditionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaSystemConditionEntry.setDescription("An entry (conceptual row) in the cmmcaSystemConditionTable. Each row specifies information about a System condition, which has an Id, severity level, description of the raised condition, the timestamp of when the condition was raised and a message of the event which resulted in the raised condition.")


class _CmmcaSystemConditionIndex_Type(Integer32):
    """Custom type cmmcaSystemConditionIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CmmcaSystemConditionIndex_Type.__name__ = "Integer32"
_CmmcaSystemConditionIndex_Object = MibTableColumn
cmmcaSystemConditionIndex = _CmmcaSystemConditionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 15, 1, 1),
    _CmmcaSystemConditionIndex_Type()
)
cmmcaSystemConditionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmmcaSystemConditionIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaSystemConditionIndex.setDescription("An arbitrary integer, selected by the local device used to identify the System Condition.")


class _CmmcaSystemConditionId_Type(Integer32):
    """Custom type cmmcaSystemConditionId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CmmcaSystemConditionId_Type.__name__ = "Integer32"
_CmmcaSystemConditionId_Object = MibTableColumn
cmmcaSystemConditionId = _CmmcaSystemConditionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 15, 1, 2),
    _CmmcaSystemConditionId_Type()
)
cmmcaSystemConditionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaSystemConditionId.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaSystemConditionId.setDescription("An unique Id of the System Condition used to identify a specific System Condition.")
_CmmcaSystemConditionSeverity_Type = CmmcaConditionStatus
_CmmcaSystemConditionSeverity_Object = MibTableColumn
cmmcaSystemConditionSeverity = _CmmcaSystemConditionSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 15, 1, 3),
    _CmmcaSystemConditionSeverity_Type()
)
cmmcaSystemConditionSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaSystemConditionSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaSystemConditionSeverity.setDescription("This object specifies the severity level of the raised condition.")
_CmmcaSystemConditionDescription_Type = SnmpAdminString
_CmmcaSystemConditionDescription_Object = MibTableColumn
cmmcaSystemConditionDescription = _CmmcaSystemConditionDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 15, 1, 4),
    _CmmcaSystemConditionDescription_Type()
)
cmmcaSystemConditionDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaSystemConditionDescription.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaSystemConditionDescription.setDescription("This object provides a breif description of the raised System Condition.")
_CmmcaSystemConditionTimeStamp_Type = DateAndTime
_CmmcaSystemConditionTimeStamp_Object = MibTableColumn
cmmcaSystemConditionTimeStamp = _CmmcaSystemConditionTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 15, 1, 5),
    _CmmcaSystemConditionTimeStamp_Type()
)
cmmcaSystemConditionTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaSystemConditionTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaSystemConditionTimeStamp.setDescription("The timestamp of when the Condition was raised.")
_CmmcaSystemConditionMessage_Type = SnmpAdminString
_CmmcaSystemConditionMessage_Object = MibTableColumn
cmmcaSystemConditionMessage = _CmmcaSystemConditionMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 1, 15, 1, 6),
    _CmmcaSystemConditionMessage_Type()
)
cmmcaSystemConditionMessage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaSystemConditionMessage.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaSystemConditionMessage.setDescription("This object provides a message about the event which resulted in the System Condition being raised.")
_CmmcaLicenseInfo_ObjectIdentity = ObjectIdentity
cmmcaLicenseInfo = _CmmcaLicenseInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 2)
)
_CmmcaRtLicensesAvailable_Type = Gauge32
_CmmcaRtLicensesAvailable_Object = MibScalar
cmmcaRtLicensesAvailable = _CmmcaRtLicensesAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 2, 1),
    _CmmcaRtLicensesAvailable_Type()
)
cmmcaRtLicensesAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRtLicensesAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRtLicensesAvailable.setUnits("agents")
if mibBuilder.loadTexts:
    cmmcaRtLicensesAvailable.setDescription("The real-time number of Expert advisor agent licenses available on this Device.")
_CmmcaTotalLicensesConfigured_Type = Gauge32
_CmmcaTotalLicensesConfigured_Object = MibScalar
cmmcaTotalLicensesConfigured = _CmmcaTotalLicensesConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 2, 2),
    _CmmcaTotalLicensesConfigured_Type()
)
cmmcaTotalLicensesConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaTotalLicensesConfigured.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaTotalLicensesConfigured.setUnits("agents")
if mibBuilder.loadTexts:
    cmmcaTotalLicensesConfigured.setDescription("The total number of Expert Agent licenses configured on this Device.")
_CmmcaThreadPool_ObjectIdentity = ObjectIdentity
cmmcaThreadPool = _CmmcaThreadPool_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 3)
)
_CmmcaTPoolRtIdleThreads_Type = Gauge32
_CmmcaTPoolRtIdleThreads_Object = MibScalar
cmmcaTPoolRtIdleThreads = _CmmcaTPoolRtIdleThreads_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 3, 1),
    _CmmcaTPoolRtIdleThreads_Type()
)
cmmcaTPoolRtIdleThreads.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaTPoolRtIdleThreads.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaTPoolRtIdleThreads.setUnits("threads")
if mibBuilder.loadTexts:
    cmmcaTPoolRtIdleThreads.setDescription("The real-time idle threads object is a real-time snapshot metric indicating the number of idle threads in the pool waiting for work. The thread pool is a cache of threads used (by application components only) for the processing of relatively short tasks. Using a thread pool eliminates the waste of resources encountered when rapidly creating and destroying threads for these types of tasks.")
_CmmcaTPoolRtRunningThreads_Type = Gauge32
_CmmcaTPoolRtRunningThreads_Object = MibScalar
cmmcaTPoolRtRunningThreads = _CmmcaTPoolRtRunningThreads_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 3, 2),
    _CmmcaTPoolRtRunningThreads_Type()
)
cmmcaTPoolRtRunningThreads.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaTPoolRtRunningThreads.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaTPoolRtRunningThreads.setUnits("threads")
if mibBuilder.loadTexts:
    cmmcaTPoolRtRunningThreads.setDescription("The real-time running threads object is a real-time snapshot metric indicating the number of running threads in the pool currently processing work. The thread pool is a cache of threads used (by application components only) for the processing of relatively short tasks. Using a thread pool eliminates the waste of resources encountered when rapidly creating and destroying threads for these types of tasks.")
_CmmcaTPoolRtCoreThreads_Type = Gauge32
_CmmcaTPoolRtCoreThreads_Object = MibScalar
cmmcaTPoolRtCoreThreads = _CmmcaTPoolRtCoreThreads_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 3, 3),
    _CmmcaTPoolRtCoreThreads_Type()
)
cmmcaTPoolRtCoreThreads.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaTPoolRtCoreThreads.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaTPoolRtCoreThreads.setUnits("threads")
if mibBuilder.loadTexts:
    cmmcaTPoolRtCoreThreads.setDescription("The real-time core threads object is a real-time snapshot metric indicating the number of threads in the pool that will never be destroyed no matter how long they remain idle. The thread pool is a cache of threads used (by application components only) for the processing of relatively short tasks. Using a thread pool eliminates the waste of resources encountered when rapidly creating and destroying threads for these types of tasks.")
_CmmcaTPoolRtMaxThreadsAvail_Type = Unsigned32
_CmmcaTPoolRtMaxThreadsAvail_Object = MibScalar
cmmcaTPoolRtMaxThreadsAvail = _CmmcaTPoolRtMaxThreadsAvail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 3, 4),
    _CmmcaTPoolRtMaxThreadsAvail_Type()
)
cmmcaTPoolRtMaxThreadsAvail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaTPoolRtMaxThreadsAvail.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaTPoolRtMaxThreadsAvail.setUnits("threads")
if mibBuilder.loadTexts:
    cmmcaTPoolRtMaxThreadsAvail.setDescription("The real-time maximum threads available object is a real-time snapshot metric indicating the maximum number of threads in the pool that can exist simultaneously. The thread pool is a cache of threads used (by application services only) for the processing of relatively short tasks. Using a thread pool eliminates the waste of resources encountered when rapidly creating and destroying threads for these types of tasks.")
_CmmcaTPoolRtMaxThreadsUsed_Type = Counter32
_CmmcaTPoolRtMaxThreadsUsed_Object = MibScalar
cmmcaTPoolRtMaxThreadsUsed = _CmmcaTPoolRtMaxThreadsUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 3, 5),
    _CmmcaTPoolRtMaxThreadsUsed_Type()
)
cmmcaTPoolRtMaxThreadsUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaTPoolRtMaxThreadsUsed.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaTPoolRtMaxThreadsUsed.setUnits("threads")
if mibBuilder.loadTexts:
    cmmcaTPoolRtMaxThreadsUsed.setDescription("The real-time maximum threads used object is a real-time snapshot metric indicating the peak number of threads in the pool that are simultaneously tasked with work to process. The thread pool is a cache of threads used (by application components only) for the processing of relatively short tasks. Using a thread pool eliminates the waste of resources encountered when rapidly creating and destroying threads for these types of tasks.")
_CmmcaRuntimeInfo_ObjectIdentity = ObjectIdentity
cmmcaRuntimeInfo = _CmmcaRuntimeInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 4)
)
_CmmcaEnvRtMaxMemUsed_Type = CounterBasedGauge64
_CmmcaEnvRtMaxMemUsed_Object = MibScalar
cmmcaEnvRtMaxMemUsed = _CmmcaEnvRtMaxMemUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 4, 1),
    _CmmcaEnvRtMaxMemUsed_Type()
)
cmmcaEnvRtMaxMemUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaEnvRtMaxMemUsed.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEnvRtMaxMemUsed.setUnits("bytes")
if mibBuilder.loadTexts:
    cmmcaEnvRtMaxMemUsed.setDescription("The real-time maximum memory used object is a real-time snapshot metric indicating the peak memory usage by the application within the runtime environment since startup. The object value is expressed as a count of bytes and indicates the high water mark of memory used simultaneously within the environment.")
_CmmcaEnvRtCurrMemUsed_Type = CounterBasedGauge64
_CmmcaEnvRtCurrMemUsed_Object = MibScalar
cmmcaEnvRtCurrMemUsed = _CmmcaEnvRtCurrMemUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 4, 2),
    _CmmcaEnvRtCurrMemUsed_Type()
)
cmmcaEnvRtCurrMemUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaEnvRtCurrMemUsed.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEnvRtCurrMemUsed.setUnits("bytes")
if mibBuilder.loadTexts:
    cmmcaEnvRtCurrMemUsed.setDescription("The real-time current memory used object is a real-time snapshot metric indicating the current memory usage by the runtime environment. The object value is expressed as a count of bytes and indicates the current amount of memory used by this runtime environment.")
_CmmcaEnvRtMaxMemAvail_Type = CounterBasedGauge64
_CmmcaEnvRtMaxMemAvail_Object = MibScalar
cmmcaEnvRtMaxMemAvail = _CmmcaEnvRtMaxMemAvail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 4, 3),
    _CmmcaEnvRtMaxMemAvail_Type()
)
cmmcaEnvRtMaxMemAvail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaEnvRtMaxMemAvail.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEnvRtMaxMemAvail.setUnits("bytes")
if mibBuilder.loadTexts:
    cmmcaEnvRtMaxMemAvail.setDescription("The real-time maximum memory available object is a real-time snapshot metric indicating the amount of memory available to the runtime environment. The object value is expresses as a count of bytes and indicates the amount of system memory available for use by the runtime environment.")
_CmmcaEnvRtCurrMemAvail_Type = CounterBasedGauge64
_CmmcaEnvRtCurrMemAvail_Object = MibScalar
cmmcaEnvRtCurrMemAvail = _CmmcaEnvRtCurrMemAvail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 4, 4),
    _CmmcaEnvRtCurrMemAvail_Type()
)
cmmcaEnvRtCurrMemAvail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaEnvRtCurrMemAvail.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEnvRtCurrMemAvail.setUnits("bytes")
if mibBuilder.loadTexts:
    cmmcaEnvRtCurrMemAvail.setDescription("The real-time current memory available object is a real-time snapshot metric indicating the amount of available memory in the runtime environment. The object value is expressed as a count of bytes and indicates the amount of current system memory claimed by the runtime environment that is not currently being used.")
_CmmcaEnvRtCurrThreadsInUse_Type = Gauge32
_CmmcaEnvRtCurrThreadsInUse_Object = MibScalar
cmmcaEnvRtCurrThreadsInUse = _CmmcaEnvRtCurrThreadsInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 4, 5),
    _CmmcaEnvRtCurrThreadsInUse_Type()
)
cmmcaEnvRtCurrThreadsInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaEnvRtCurrThreadsInUse.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEnvRtCurrThreadsInUse.setUnits("threads")
if mibBuilder.loadTexts:
    cmmcaEnvRtCurrThreadsInUse.setDescription("The real-time current threads in use object is a real-time snapshot metric indicating a count of threads that are in use in the runtime environment. The number of threads in use by the runtime environment include all of the Cisco MMCA standalone and thread pool threads as well as those threads created by the web application server running within the same runtime environment.")
_CmmcaEnvMaxThreadsUsed_Type = Unsigned32
_CmmcaEnvMaxThreadsUsed_Object = MibScalar
cmmcaEnvMaxThreadsUsed = _CmmcaEnvMaxThreadsUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 4, 6),
    _CmmcaEnvMaxThreadsUsed_Type()
)
cmmcaEnvMaxThreadsUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaEnvMaxThreadsUsed.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEnvMaxThreadsUsed.setUnits("threads")
if mibBuilder.loadTexts:
    cmmcaEnvMaxThreadsUsed.setDescription("The real-time maximum threads used object is a real-time snapshot metric indicating the peak amount of threads used simultaneously in the runtime environment since startup. The maximum number of threads used by the runtime environment includes all Cisco MMCA standalone and thread pool threads as well as threads created by the web application server running within the same runtime environment.")
_CmmcaEnvRtUpTime_Type = Counter64
_CmmcaEnvRtUpTime_Object = MibScalar
cmmcaEnvRtUpTime = _CmmcaEnvRtUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 4, 7),
    _CmmcaEnvRtUpTime_Type()
)
cmmcaEnvRtUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaEnvRtUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEnvRtUpTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cmmcaEnvRtUpTime.setDescription("The real-time up time object is a real-time snapshot metric indicating how long the CUEA application has been running. The object value is expressed as a count of milliseconds that have elapsed since the application began executing.")
_CmmcaRtMsgQMemPercentUsage_Type = Gauge32
_CmmcaRtMsgQMemPercentUsage_Object = MibScalar
cmmcaRtMsgQMemPercentUsage = _CmmcaRtMsgQMemPercentUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 4, 8),
    _CmmcaRtMsgQMemPercentUsage_Type()
)
cmmcaRtMsgQMemPercentUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRtMsgQMemPercentUsage.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRtMsgQMemPercentUsage.setUnits("percentage")
if mibBuilder.loadTexts:
    cmmcaRtMsgQMemPercentUsage.setDescription("The percentage of available message bus memory in use. All services in CUEA communicate using a message bus.")
_CmmcaMaxMsgQMemAvail_Type = CounterBasedGauge64
_CmmcaMaxMsgQMemAvail_Object = MibScalar
cmmcaMaxMsgQMemAvail = _CmmcaMaxMsgQMemAvail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 4, 9),
    _CmmcaMaxMsgQMemAvail_Type()
)
cmmcaMaxMsgQMemAvail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMaxMsgQMemAvail.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMaxMsgQMemAvail.setUnits("bytes")
if mibBuilder.loadTexts:
    cmmcaMaxMsgQMemAvail.setDescription("The actual amount of available message bus memory for use. All services in CUEA communicate using a message bus.")
_CmmcaRtCongested_Type = TruthValue
_CmmcaRtCongested_Object = MibScalar
cmmcaRtCongested = _CmmcaRtCongested_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 4, 10),
    _CmmcaRtCongested_Type()
)
cmmcaRtCongested.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRtCongested.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRtCongested.setDescription("An object indicating whether or not the device is congested as determined by an internal heuristic.")
_CmmcaServices_ObjectIdentity = ObjectIdentity
cmmcaServices = _CmmcaServices_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5)
)
_CmmcaServiceTable_Object = MibTable
cmmcaServiceTable = _CmmcaServiceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cmmcaServiceTable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaServiceTable.setDescription("This table lists all functional services that make up Cisco Unified Expert Advisor (CUEA) application. Each service performs a specific task. The various services are Contact Manager(CM), Resource Manager (RM), Work Assigner (WA), Media Platform Adapter (MPA), Business Rules Engine (BRE), ICMGateway (ICMGW), Resource Desktop Adapter (RDA), Reporting Adapter(RA) and Reporting Subsystem (RS). Note that, not all services will be found on all Devices. There could be potentially multiple instances of each service (identified by CmmcaServiceType) running on the same Cisco Unified Expert Advisor Device. Each service is given a unique service index by the SNMP agent upon startup and this same index is used in other sparsely dependent tables, specifically cmmcaServiceInfo tables (viz; cmmcaRmTable, cmmcaCmTable, cmmcaRdaTable, cmmcaBreTable, cmmcaWaTable, cmmcaMpaTable, cmmcaRaTable, cmmcaRsTable and cmmcaIcmgwTable) based on cmmcaServiceType. For eg: All service entries with cmmcaServiceType 'cm' will have entries in cmmcaCmTable, and all service entries with cmmcaServiceType 'rm' will have entries in cmmcaRmTable and so on. This table is read-only for an NMS and is populated by SNMP agent upon startup. It cannot be modified during runtime.")
_CmmcaServiceEntry_Object = MibTableRow
cmmcaServiceEntry = _CmmcaServiceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1, 1)
)
cmmcaServiceEntry.setIndexNames(
    (0, "CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceIndex"),
)
if mibBuilder.loadTexts:
    cmmcaServiceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaServiceEntry.setDescription("This entry defines a row in the cmmcaServiceTable. Each Service Entry has an arbitrarily assigned index,ie; cmmcaServiceIndex, a service type,ie; cmmcaServiceType (which is an enumerated list of services present on this managed device) and a list of other entries. The cmmcaServiceIndex is used in other tables having a sparse dependent relationship with cmmcaServiceTable.")


class _CmmcaServiceIndex_Type(CmmcaIndex):
    """Custom type cmmcaServiceIndex based on CmmcaIndex"""
    subtypeSpec = CmmcaIndex.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CmmcaServiceIndex_Type.__name__ = "CmmcaIndex"
_CmmcaServiceIndex_Object = MibTableColumn
cmmcaServiceIndex = _CmmcaServiceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1, 1, 1),
    _CmmcaServiceIndex_Type()
)
cmmcaServiceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmmcaServiceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaServiceIndex.setDescription("The service index is a value that uniquely identifies an entry in the service table. The value is arbitrarily assigned by the SNMP agent.")
_CmmcaServiceType_Type = CmmcaServiceType
_CmmcaServiceType_Object = MibTableColumn
cmmcaServiceType = _CmmcaServiceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1, 1, 2),
    _CmmcaServiceType_Type()
)
cmmcaServiceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaServiceType.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaServiceType.setDescription("The service type object identifies the type of Cisco Unified Expert Advisor functional service, see CmmcaServiceType Textual convention for more information.")
_CmmcaServiceName_Type = SnmpAdminString
_CmmcaServiceName_Object = MibTableColumn
cmmcaServiceName = _CmmcaServiceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1, 1, 3),
    _CmmcaServiceName_Type()
)
cmmcaServiceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaServiceName.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaServiceName.setDescription("The service name object is a user-intuitive textual name for the application service.")
_CmmcaServiceStatus_Type = CmmcaServiceStatus
_CmmcaServiceStatus_Object = MibTableColumn
cmmcaServiceStatus = _CmmcaServiceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1, 1, 4),
    _CmmcaServiceStatus_Type()
)
cmmcaServiceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaServiceStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaServiceStatus.setDescription("The service status object is the last known status of the application service.")


class _CmmcaServiceIntPeriod_Type(Gauge32):
    """Custom type cmmcaServiceIntPeriod based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1440),
    )


_CmmcaServiceIntPeriod_Type.__name__ = "Gauge32"
_CmmcaServiceIntPeriod_Object = MibTableColumn
cmmcaServiceIntPeriod = _CmmcaServiceIntPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1, 1, 5),
    _CmmcaServiceIntPeriod_Type()
)
cmmcaServiceIntPeriod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaServiceIntPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaServiceIntPeriod.setUnits("minutes")
if mibBuilder.loadTexts:
    cmmcaServiceIntPeriod.setDescription("This object defines the interval window over which values of certain MIB objects of the corresponding service are calculated. Each service entry defined in cmmcaServiceTable has corresponding entries in a related table in cmmcaServiceInfo that are identified by the same index and hence have sparse dependent relationship. For eg: if cmmcaServiceIntPeriod is 30 min for a service of type Reporting Subsystem(rs), then cmmcaRsIntResourceEventDetailRecords interval object in cmmcaRsTable for this service, reports the number of ResourceEventDetailRecords written into the database in the last 30 min interval.")
_CmmcaRtRoutingDomain_Type = SnmpAdminString
_CmmcaRtRoutingDomain_Object = MibTableColumn
cmmcaRtRoutingDomain = _CmmcaRtRoutingDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1, 1, 6),
    _CmmcaRtRoutingDomain_Type()
)
cmmcaRtRoutingDomain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRtRoutingDomain.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRtRoutingDomain.setDescription("The routing domain, a descriptive text, that specifies the service is in.")
_CmmcaRtLogLevel_Type = CmmcaSeverityLevel
_CmmcaRtLogLevel_Object = MibTableColumn
cmmcaRtLogLevel = _CmmcaRtLogLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1, 1, 7),
    _CmmcaRtLogLevel_Type()
)
cmmcaRtLogLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRtLogLevel.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRtLogLevel.setDescription("The current log level of the service. A log level acts as a filter to decide which events will be logged. Hence a log level has the same values as defined in CmmcaSeverityLevel. A log level will enable the service to log events that have atleast the designated severity. For eg: a log level set to warning(5) will only log events that have a level of atleast warning(5) severity; ie; All emergency(1), alert(2), critical(3), error(4), warning(5) events will be logged. 'emergency': This log level indicates that only events of such severity will be logged. . 'alert': This log level indicates that all emergency and alert events will be logged. 'critical': This log level indicates that all emergency, alert and critical events will be logged. 'error': This log level indicates that all emergency, alert, critical and error level events will be logged. 'warning': This log level indicates that all emergency, alert, critical, error and warning events will be logged. 'notice': This log level indicates that all emergency, alert, critical, error, warning and notice level events will be logged. 'informational': This log level indicates that all emergency, alert, critical, error, warning, notice and informational events will be logged. 'debug': This log level indicates that all emergency, alert, critical, error, warning, notice and debug level events will be logged.")
_CmmcaRtTraceMask_Type = SnmpAdminString
_CmmcaRtTraceMask_Object = MibTableColumn
cmmcaRtTraceMask = _CmmcaRtTraceMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1, 1, 8),
    _CmmcaRtTraceMask_Type()
)
cmmcaRtTraceMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRtTraceMask.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRtTraceMask.setDescription("The current trace mask for debugging for the service.")
_CmmcaRtMessageThroughput_Type = Gauge32
_CmmcaRtMessageThroughput_Object = MibTableColumn
cmmcaRtMessageThroughput = _CmmcaRtMessageThroughput_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1, 1, 9),
    _CmmcaRtMessageThroughput_Type()
)
cmmcaRtMessageThroughput.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRtMessageThroughput.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRtMessageThroughput.setUnits("messages per second")
if mibBuilder.loadTexts:
    cmmcaRtMessageThroughput.setDescription("The Average message throughput in messages/sec per service.")
_CmmcaRtUptime_Type = Counter64
_CmmcaRtUptime_Object = MibTableColumn
cmmcaRtUptime = _CmmcaRtUptime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1, 1, 10),
    _CmmcaRtUptime_Type()
)
cmmcaRtUptime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRtUptime.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRtUptime.setUnits("seconds")
if mibBuilder.loadTexts:
    cmmcaRtUptime.setDescription("The total number of seconds the service has been up.")
_CmmcaRtMsgReceived_Type = Counter64
_CmmcaRtMsgReceived_Object = MibTableColumn
cmmcaRtMsgReceived = _CmmcaRtMsgReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1, 1, 11),
    _CmmcaRtMsgReceived_Type()
)
cmmcaRtMsgReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRtMsgReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRtMsgReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRtMsgReceived.setDescription("The total number of messages received by the service since application start time specified by cmmcaStartTime.")
_CmmcaMaxThreadsAvailable_Type = Unsigned32
_CmmcaMaxThreadsAvailable_Object = MibTableColumn
cmmcaMaxThreadsAvailable = _CmmcaMaxThreadsAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1, 1, 12),
    _CmmcaMaxThreadsAvailable_Type()
)
cmmcaMaxThreadsAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMaxThreadsAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMaxThreadsAvailable.setUnits("threads")
if mibBuilder.loadTexts:
    cmmcaMaxThreadsAvailable.setDescription("The Maximum number of threads available for this Service.")
_CmmcaRtThreadsInUse_Type = Gauge32
_CmmcaRtThreadsInUse_Object = MibTableColumn
cmmcaRtThreadsInUse = _CmmcaRtThreadsInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 5, 1, 1, 13),
    _CmmcaRtThreadsInUse_Type()
)
cmmcaRtThreadsInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRtThreadsInUse.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRtThreadsInUse.setUnits("threads")
if mibBuilder.loadTexts:
    cmmcaRtThreadsInUse.setDescription("Number of threads currently running for this Service.")
_CmmcaServiceInfo_ObjectIdentity = ObjectIdentity
cmmcaServiceInfo = _CmmcaServiceInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6)
)
_CmmcaRmTable_Object = MibTable
cmmcaRmTable = _CmmcaRmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cmmcaRmTable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmTable.setDescription("This table describes the Resource Manager (RM) Service instances configured on this Device. The Resource Manager (RM) is responsible for maintaining the state of assignable resources, e.g. agents. The RM interfaces to the Work Assigner, Media Platform Interface, Resource Desktop Adapter and Business Rules Engine. Resource state is a function of information obtained from the actual resource and a rule set. Each RM only participates with in a single routing domain, and therefore only talks to a single Work Assigner. Each RM is also tied to a single MPA, and one or more RDAs that are dedicated to the RM. The BRE can be shared with other components (other RMs, and other CMs) This table has a sparse dependent relationship with the cmmcaServiceTable and hence uses the index of that table.")
_CmmcaRmEntry_Object = MibTableRow
cmmcaRmEntry = _CmmcaRmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 1, 1)
)
cmmcaRmEntry.setIndexNames(
    (0, "CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceIndex"),
)
if mibBuilder.loadTexts:
    cmmcaRmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmEntry.setDescription("Each entry represents a configured RM service on the Device. The index in cmmcaServiceTable indexes each entry.")
_CmmcaRmRtAgentsLoggedIn_Type = Gauge32
_CmmcaRmRtAgentsLoggedIn_Object = MibTableColumn
cmmcaRmRtAgentsLoggedIn = _CmmcaRmRtAgentsLoggedIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 1, 1, 1),
    _CmmcaRmRtAgentsLoggedIn_Type()
)
cmmcaRmRtAgentsLoggedIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsLoggedIn.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsLoggedIn.setUnits("agents")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsLoggedIn.setDescription("The Real Time indicator of the number of agents currently logged in.")
_CmmcaRmRtAgentsOnCalls_Type = Gauge32
_CmmcaRmRtAgentsOnCalls_Object = MibTableColumn
cmmcaRmRtAgentsOnCalls = _CmmcaRmRtAgentsOnCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 1, 1, 2),
    _CmmcaRmRtAgentsOnCalls_Type()
)
cmmcaRmRtAgentsOnCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsOnCalls.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsOnCalls.setUnits("agents")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsOnCalls.setDescription("The real Time indicator of the number of agents currently on calls.")
_CmmcaRmRtAgentsReserved_Type = Gauge32
_CmmcaRmRtAgentsReserved_Object = MibTableColumn
cmmcaRmRtAgentsReserved = _CmmcaRmRtAgentsReserved_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 1, 1, 3),
    _CmmcaRmRtAgentsReserved_Type()
)
cmmcaRmRtAgentsReserved.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsReserved.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsReserved.setUnits("agents")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsReserved.setDescription("The real Time indicator of the number of agents currently in the reserved state.")
_CmmcaRmRtAgentsWrapUp_Type = Gauge32
_CmmcaRmRtAgentsWrapUp_Object = MibTableColumn
cmmcaRmRtAgentsWrapUp = _CmmcaRmRtAgentsWrapUp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 1, 1, 4),
    _CmmcaRmRtAgentsWrapUp_Type()
)
cmmcaRmRtAgentsWrapUp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsWrapUp.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsWrapUp.setUnits("agents")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsWrapUp.setDescription("The real Time indicator of the number of agents currently wrapping up a call.")
_CmmcaRmRtAgentsReady_Type = Gauge32
_CmmcaRmRtAgentsReady_Object = MibTableColumn
cmmcaRmRtAgentsReady = _CmmcaRmRtAgentsReady_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 1, 1, 5),
    _CmmcaRmRtAgentsReady_Type()
)
cmmcaRmRtAgentsReady.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsReady.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsReady.setUnits("agents")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsReady.setDescription("The real Time indicator of the number of agents currently in the ready state.")
_CmmcaRmRtAgentsNoQueue_Type = Gauge32
_CmmcaRmRtAgentsNoQueue_Object = MibTableColumn
cmmcaRmRtAgentsNoQueue = _CmmcaRmRtAgentsNoQueue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 1, 1, 6),
    _CmmcaRmRtAgentsNoQueue_Type()
)
cmmcaRmRtAgentsNoQueue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsNoQueue.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsNoQueue.setUnits("agents")
if mibBuilder.loadTexts:
    cmmcaRmRtAgentsNoQueue.setDescription("The real Time indicator of the number of agents currently unallocated in any queue (most likely a configuration error).")
_CmmcaRmAggNumOffersAccept_Type = Counter64
_CmmcaRmAggNumOffersAccept_Object = MibTableColumn
cmmcaRmAggNumOffersAccept = _CmmcaRmAggNumOffersAccept_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 1, 1, 7),
    _CmmcaRmAggNumOffersAccept_Type()
)
cmmcaRmAggNumOffersAccept.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRmAggNumOffersAccept.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmAggNumOffersAccept.setUnits("offers")
if mibBuilder.loadTexts:
    cmmcaRmAggNumOffersAccept.setDescription("The number of offers accepted since application start time specified by cmmcaStartTime.")
_CmmcaRmIntNumOffersAccept_Type = Gauge32
_CmmcaRmIntNumOffersAccept_Object = MibTableColumn
cmmcaRmIntNumOffersAccept = _CmmcaRmIntNumOffersAccept_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 1, 1, 8),
    _CmmcaRmIntNumOffersAccept_Type()
)
cmmcaRmIntNumOffersAccept.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRmIntNumOffersAccept.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmIntNumOffersAccept.setUnits("offers")
if mibBuilder.loadTexts:
    cmmcaRmIntNumOffersAccept.setDescription("The number of offers accepted over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRmAggNumOffersReject_Type = Counter64
_CmmcaRmAggNumOffersReject_Object = MibTableColumn
cmmcaRmAggNumOffersReject = _CmmcaRmAggNumOffersReject_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 1, 1, 9),
    _CmmcaRmAggNumOffersReject_Type()
)
cmmcaRmAggNumOffersReject.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRmAggNumOffersReject.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmAggNumOffersReject.setUnits("offers")
if mibBuilder.loadTexts:
    cmmcaRmAggNumOffersReject.setDescription("The number of offers rejected since application start time specified by cmmcaStartTime.")
_CmmcaRmIntNumOffersReject_Type = Gauge32
_CmmcaRmIntNumOffersReject_Object = MibTableColumn
cmmcaRmIntNumOffersReject = _CmmcaRmIntNumOffersReject_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 1, 1, 10),
    _CmmcaRmIntNumOffersReject_Type()
)
cmmcaRmIntNumOffersReject.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRmIntNumOffersReject.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmIntNumOffersReject.setUnits("offers")
if mibBuilder.loadTexts:
    cmmcaRmIntNumOffersReject.setDescription("The number of offers rejected over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRmAggNumOffersTimedOut_Type = Counter64
_CmmcaRmAggNumOffersTimedOut_Object = MibTableColumn
cmmcaRmAggNumOffersTimedOut = _CmmcaRmAggNumOffersTimedOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 1, 1, 11),
    _CmmcaRmAggNumOffersTimedOut_Type()
)
cmmcaRmAggNumOffersTimedOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRmAggNumOffersTimedOut.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmAggNumOffersTimedOut.setUnits("offers")
if mibBuilder.loadTexts:
    cmmcaRmAggNumOffersTimedOut.setDescription("The number of offers that timed out since application start time specified by cmmcaStartTime.")
_CmmcaRmIntNumOffersTimedOut_Type = Gauge32
_CmmcaRmIntNumOffersTimedOut_Object = MibTableColumn
cmmcaRmIntNumOffersTimedOut = _CmmcaRmIntNumOffersTimedOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 1, 1, 12),
    _CmmcaRmIntNumOffersTimedOut_Type()
)
cmmcaRmIntNumOffersTimedOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRmIntNumOffersTimedOut.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmIntNumOffersTimedOut.setUnits("offers")
if mibBuilder.loadTexts:
    cmmcaRmIntNumOffersTimedOut.setDescription("The number of offers that timed out over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaCmTable_Object = MibTable
cmmcaCmTable = _CmmcaCmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2)
)
if mibBuilder.loadTexts:
    cmmcaCmTable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmTable.setDescription("This table describes CM instances configured on this Device. The Contact Manager (CM) service is responsible for the handling of call requests and maintaining contact state. Instances may load share as well as support different types of contacts. This service is a critical funnel point to the rest of the system. CM uses BRE to help direct call flow decision making. The CM must be able to transparently scale and provide for fault tolerance. This is best modeled as the CM receiving work from a virtual queue. The CM only participates within a single routing domain, and therefore only talks to a single Work Assigner. Each CM is also tied to a single MPA. The BRE used by the CM can be shared among components (both CMs and RMs). This table has a sparse dependent relationship with the cmmcaServiceTable and hence uses its index.")
_CmmcaCmEntry_Object = MibTableRow
cmmcaCmEntry = _CmmcaCmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1)
)
cmmcaCmEntry.setIndexNames(
    (0, "CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceIndex"),
)
if mibBuilder.loadTexts:
    cmmcaCmEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmEntry.setDescription("Each Entry represents a configured CM service. The index in cmmcaServiceTable indexes each entry.")
_CmmcaCmRtNumActiveCalls_Type = Gauge32
_CmmcaCmRtNumActiveCalls_Object = MibTableColumn
cmmcaCmRtNumActiveCalls = _CmmcaCmRtNumActiveCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 1),
    _CmmcaCmRtNumActiveCalls_Type()
)
cmmcaCmRtNumActiveCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmRtNumActiveCalls.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmRtNumActiveCalls.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaCmRtNumActiveCalls.setDescription("The real time indicator of the number of active calls.")
_CmmcaCmRtNumCallTrying_Type = Gauge32
_CmmcaCmRtNumCallTrying_Object = MibTableColumn
cmmcaCmRtNumCallTrying = _CmmcaCmRtNumCallTrying_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 2),
    _CmmcaCmRtNumCallTrying_Type()
)
cmmcaCmRtNumCallTrying.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallTrying.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallTrying.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallTrying.setDescription("The real time indicator of the number of calls where a contact is created; BRE script is started.")
_CmmcaCmRtNumCallRingBack_Type = Gauge32
_CmmcaCmRtNumCallRingBack_Object = MibTableColumn
cmmcaCmRtNumCallRingBack = _CmmcaCmRtNumCallRingBack_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 3),
    _CmmcaCmRtNumCallRingBack_Type()
)
cmmcaCmRtNumCallRingBack.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallRingBack.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallRingBack.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallRingBack.setDescription("The real time indicator of the number of calls which are currently receiving ringback.")
_CmmcaCmRtNumCallConnecting_Type = Gauge32
_CmmcaCmRtNumCallConnecting_Object = MibTableColumn
cmmcaCmRtNumCallConnecting = _CmmcaCmRtNumCallConnecting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 4),
    _CmmcaCmRtNumCallConnecting_Type()
)
cmmcaCmRtNumCallConnecting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallConnecting.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallConnecting.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallConnecting.setDescription("The real time indicator of the number of calls where a resource has been identified selected and the call is in the process of being connected.")
_CmmcaCmRtNumCallConnected_Type = Gauge32
_CmmcaCmRtNumCallConnected_Object = MibTableColumn
cmmcaCmRtNumCallConnected = _CmmcaCmRtNumCallConnected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 5),
    _CmmcaCmRtNumCallConnected_Type()
)
cmmcaCmRtNumCallConnected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallConnected.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallConnected.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallConnected.setDescription("The real time indicator of the number of calls in which a contact is connected to one or more participant (e.g., self-service, agents, conference).")
_CmmcaCmRtNumCallInitial_Type = Gauge32
_CmmcaCmRtNumCallInitial_Object = MibTableColumn
cmmcaCmRtNumCallInitial = _CmmcaCmRtNumCallInitial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 6),
    _CmmcaCmRtNumCallInitial_Type()
)
cmmcaCmRtNumCallInitial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallInitial.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallInitial.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallInitial.setDescription("The real time indicator of the number of calls in which a contact is in initial state.")
_CmmcaCmAggNumCallArrivals_Type = Counter64
_CmmcaCmAggNumCallArrivals_Object = MibTableColumn
cmmcaCmAggNumCallArrivals = _CmmcaCmAggNumCallArrivals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 7),
    _CmmcaCmAggNumCallArrivals_Type()
)
cmmcaCmAggNumCallArrivals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmAggNumCallArrivals.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmAggNumCallArrivals.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaCmAggNumCallArrivals.setDescription("Number of new calls which arrived at the Contact Manager since application start time specified by cmmcaStartTime.")
_CmmcaCmIntNumCallArrivals_Type = Gauge32
_CmmcaCmIntNumCallArrivals_Object = MibTableColumn
cmmcaCmIntNumCallArrivals = _CmmcaCmIntNumCallArrivals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 8),
    _CmmcaCmIntNumCallArrivals_Type()
)
cmmcaCmIntNumCallArrivals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmIntNumCallArrivals.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmIntNumCallArrivals.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaCmIntNumCallArrivals.setDescription("Number of new calls which arrived at the Contact Manager over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaCmRtNumCallRejecting_Type = Gauge32
_CmmcaCmRtNumCallRejecting_Object = MibTableColumn
cmmcaCmRtNumCallRejecting = _CmmcaCmRtNumCallRejecting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 9),
    _CmmcaCmRtNumCallRejecting_Type()
)
cmmcaCmRtNumCallRejecting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallRejecting.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallRejecting.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallRejecting.setDescription("The real time indicator of the number of calls which could not be accepted and processed (e.g. due to invalid call, lack of system resources or licenses, or no agent available) and are currently in the process of being rejected.")
_CmmcaCmRtNumCallTransferring_Type = Gauge32
_CmmcaCmRtNumCallTransferring_Object = MibTableColumn
cmmcaCmRtNumCallTransferring = _CmmcaCmRtNumCallTransferring_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 10),
    _CmmcaCmRtNumCallTransferring_Type()
)
cmmcaCmRtNumCallTransferring.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallTransferring.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallTransferring.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallTransferring.setDescription("The real time indicator of the number of calls in which participant changes are currently in progress (e.g.,participant adds/removes like conferencing, redirecting or transferring).")
_CmmcaCmRtNumCallTerminating_Type = Gauge32
_CmmcaCmRtNumCallTerminating_Object = MibTableColumn
cmmcaCmRtNumCallTerminating = _CmmcaCmRtNumCallTerminating_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 11),
    _CmmcaCmRtNumCallTerminating_Type()
)
cmmcaCmRtNumCallTerminating.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallTerminating.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallTerminating.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaCmRtNumCallTerminating.setDescription("The real time indicator of the number of calls which are currently terminating because all parties but one have disconnected.")
_CmmcaCmAggAvgCallDurationTime_Type = Gauge32
_CmmcaCmAggAvgCallDurationTime_Object = MibTableColumn
cmmcaCmAggAvgCallDurationTime = _CmmcaCmAggAvgCallDurationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 12),
    _CmmcaCmAggAvgCallDurationTime_Type()
)
cmmcaCmAggAvgCallDurationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmAggAvgCallDurationTime.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmAggAvgCallDurationTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cmmcaCmAggAvgCallDurationTime.setDescription("The average call handling time since application start time specified by cmmcaStartTime.")
_CmmcaCmIntAvgCallDurationTime_Type = Gauge32
_CmmcaCmIntAvgCallDurationTime_Object = MibTableColumn
cmmcaCmIntAvgCallDurationTime = _CmmcaCmIntAvgCallDurationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 13),
    _CmmcaCmIntAvgCallDurationTime_Type()
)
cmmcaCmIntAvgCallDurationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmIntAvgCallDurationTime.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmIntAvgCallDurationTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cmmcaCmIntAvgCallDurationTime.setDescription("The average call handling time over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaCmAggMaxCallDurationTime_Type = Integer32
_CmmcaCmAggMaxCallDurationTime_Object = MibTableColumn
cmmcaCmAggMaxCallDurationTime = _CmmcaCmAggMaxCallDurationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 14),
    _CmmcaCmAggMaxCallDurationTime_Type()
)
cmmcaCmAggMaxCallDurationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallDurationTime.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallDurationTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallDurationTime.setDescription("The maximum call handling time since application start time specified by cmmcaStartTime.")
_CmmcaCmIntMaxCallDurationTime_Type = Integer32
_CmmcaCmIntMaxCallDurationTime_Object = MibTableColumn
cmmcaCmIntMaxCallDurationTime = _CmmcaCmIntMaxCallDurationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 15),
    _CmmcaCmIntMaxCallDurationTime_Type()
)
cmmcaCmIntMaxCallDurationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmIntMaxCallDurationTime.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmIntMaxCallDurationTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cmmcaCmIntMaxCallDurationTime.setDescription("The maximum call handling time over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaCmAggMaxCallDurationTimeDt_Type = DateAndTime
_CmmcaCmAggMaxCallDurationTimeDt_Object = MibTableColumn
cmmcaCmAggMaxCallDurationTimeDt = _CmmcaCmAggMaxCallDurationTimeDt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 16),
    _CmmcaCmAggMaxCallDurationTimeDt_Type()
)
cmmcaCmAggMaxCallDurationTimeDt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallDurationTimeDt.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallDurationTimeDt.setDescription("The timestamp when the maximum call duration time since application start time, cmmcaStartTime, has occurred.")
_CmmcaCmIntMaxCallDurationTimeDt_Type = DateAndTime
_CmmcaCmIntMaxCallDurationTimeDt_Object = MibTableColumn
cmmcaCmIntMaxCallDurationTimeDt = _CmmcaCmIntMaxCallDurationTimeDt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 17),
    _CmmcaCmIntMaxCallDurationTimeDt_Type()
)
cmmcaCmIntMaxCallDurationTimeDt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmIntMaxCallDurationTimeDt.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmIntMaxCallDurationTimeDt.setDescription("The timestamp of when the maximum call duration time over the last interval, specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable, occurred.")
_CmmcaCmAggAvgCallInQueueTime_Type = Gauge32
_CmmcaCmAggAvgCallInQueueTime_Object = MibTableColumn
cmmcaCmAggAvgCallInQueueTime = _CmmcaCmAggAvgCallInQueueTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 18),
    _CmmcaCmAggAvgCallInQueueTime_Type()
)
cmmcaCmAggAvgCallInQueueTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmAggAvgCallInQueueTime.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmAggAvgCallInQueueTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cmmcaCmAggAvgCallInQueueTime.setDescription("The average call time in queue since application start time specified by cmmcaStartTime.")
_CmmcaCmIntAvgCallInQueueTime_Type = Gauge32
_CmmcaCmIntAvgCallInQueueTime_Object = MibTableColumn
cmmcaCmIntAvgCallInQueueTime = _CmmcaCmIntAvgCallInQueueTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 19),
    _CmmcaCmIntAvgCallInQueueTime_Type()
)
cmmcaCmIntAvgCallInQueueTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmIntAvgCallInQueueTime.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmIntAvgCallInQueueTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cmmcaCmIntAvgCallInQueueTime.setDescription("The average call time in queue over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaCmAggMaxCallInQueueTime_Type = Integer32
_CmmcaCmAggMaxCallInQueueTime_Object = MibTableColumn
cmmcaCmAggMaxCallInQueueTime = _CmmcaCmAggMaxCallInQueueTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 20),
    _CmmcaCmAggMaxCallInQueueTime_Type()
)
cmmcaCmAggMaxCallInQueueTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallInQueueTime.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallInQueueTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallInQueueTime.setDescription("The maximum call time in queue since application start time specified by cmmcaStartTime.")
_CmmcaCmIntMaxCallInQueueTime_Type = Integer32
_CmmcaCmIntMaxCallInQueueTime_Object = MibTableColumn
cmmcaCmIntMaxCallInQueueTime = _CmmcaCmIntMaxCallInQueueTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 21),
    _CmmcaCmIntMaxCallInQueueTime_Type()
)
cmmcaCmIntMaxCallInQueueTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmIntMaxCallInQueueTime.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmIntMaxCallInQueueTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cmmcaCmIntMaxCallInQueueTime.setDescription("The maximum call time in queue over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaCmAggMaxCallInQueueTimeDt_Type = DateAndTime
_CmmcaCmAggMaxCallInQueueTimeDt_Object = MibTableColumn
cmmcaCmAggMaxCallInQueueTimeDt = _CmmcaCmAggMaxCallInQueueTimeDt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 22),
    _CmmcaCmAggMaxCallInQueueTimeDt_Type()
)
cmmcaCmAggMaxCallInQueueTimeDt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallInQueueTimeDt.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallInQueueTimeDt.setDescription("The timestamp of when the maximum call time in queue since application start(cmmcaStartTime), occurred.")
_CmmcaCmIntMaxCallInQueueTimeDt_Type = DateAndTime
_CmmcaCmIntMaxCallInQueueTimeDt_Object = MibTableColumn
cmmcaCmIntMaxCallInQueueTimeDt = _CmmcaCmIntMaxCallInQueueTimeDt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 23),
    _CmmcaCmIntMaxCallInQueueTimeDt_Type()
)
cmmcaCmIntMaxCallInQueueTimeDt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmIntMaxCallInQueueTimeDt.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmIntMaxCallInQueueTimeDt.setDescription("The timestamp of when the maximum call time in queue over the last interval, specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable, occurred.")
_CmmcaCmAggAvgCallArrivalRate_Type = Gauge32
_CmmcaCmAggAvgCallArrivalRate_Object = MibTableColumn
cmmcaCmAggAvgCallArrivalRate = _CmmcaCmAggAvgCallArrivalRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 24),
    _CmmcaCmAggAvgCallArrivalRate_Type()
)
cmmcaCmAggAvgCallArrivalRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmAggAvgCallArrivalRate.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmAggAvgCallArrivalRate.setUnits("calls per minute")
if mibBuilder.loadTexts:
    cmmcaCmAggAvgCallArrivalRate.setDescription("The average call arrival rate since application start time specified by cmmcaStartTime.")
_CmmcaCmAggMaxCallArrivalRate_Type = Integer32
_CmmcaCmAggMaxCallArrivalRate_Object = MibTableColumn
cmmcaCmAggMaxCallArrivalRate = _CmmcaCmAggMaxCallArrivalRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 25),
    _CmmcaCmAggMaxCallArrivalRate_Type()
)
cmmcaCmAggMaxCallArrivalRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallArrivalRate.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallArrivalRate.setUnits("calls per minute")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallArrivalRate.setDescription("The maximum of interval average call arrival rate, displayed by cmmcaCmIntAvgCallArrivalRate, since application start time, specified by cmmcaStartTime.")
_CmmcaCmAggMaxCallArrivalRateDt_Type = DateAndTime
_CmmcaCmAggMaxCallArrivalRateDt_Object = MibTableColumn
cmmcaCmAggMaxCallArrivalRateDt = _CmmcaCmAggMaxCallArrivalRateDt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 26),
    _CmmcaCmAggMaxCallArrivalRateDt_Type()
)
cmmcaCmAggMaxCallArrivalRateDt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallArrivalRateDt.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmAggMaxCallArrivalRateDt.setDescription("The timestamp of when the maximum call arrival rate since application start (cmmcaStartTime), occurred.")
_CmmcaCmIntAvgCallArrivalRate_Type = Gauge32
_CmmcaCmIntAvgCallArrivalRate_Object = MibTableColumn
cmmcaCmIntAvgCallArrivalRate = _CmmcaCmIntAvgCallArrivalRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 2, 1, 27),
    _CmmcaCmIntAvgCallArrivalRate_Type()
)
cmmcaCmIntAvgCallArrivalRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaCmIntAvgCallArrivalRate.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmIntAvgCallArrivalRate.setUnits("calls per minute")
if mibBuilder.loadTexts:
    cmmcaCmIntAvgCallArrivalRate.setDescription("The average rate of calls over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRdaTable_Object = MibTable
cmmcaRdaTable = _CmmcaRdaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 3)
)
if mibBuilder.loadTexts:
    cmmcaRdaTable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRdaTable.setDescription("This table lists all Resource Desktop Adapter services configured on this Device. The Resource Desktop Adapter (RDA) is used by the RM to communicate to the user interface of the Resource (or Agent). This component provides a normalized interface (RDI-Resource desktop interface) to the Resource Manager that removes the differences between communicating to different types of desktops (such as CTIOS, Presence, Web Based, etc) or Resources (such as occasional or traditional agents). This type of communication typically includes requests like: - Log In or Log Out a resource from the desktop - Set the presence state of the desktop to a particular state - Show a precall message to the resource - Offer a task to the resource and get a response Each RDA is tied to a single Resource Manager, but each Resource Manager may talk to many RDAs. This table has a sparse dependent relationship with cmmcaServiceTable and hence uses its index.")
_CmmcaRdaEntry_Object = MibTableRow
cmmcaRdaEntry = _CmmcaRdaEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 3, 1)
)
cmmcaRdaEntry.setIndexNames(
    (0, "CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceIndex"),
)
if mibBuilder.loadTexts:
    cmmcaRdaEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRdaEntry.setDescription("Each entry represents a configured RDA service. The cmmcaServiceTable index is used to index each entry in this table.")
_CmmcaRdaAggNumMsgProc_Type = Counter64
_CmmcaRdaAggNumMsgProc_Object = MibTableColumn
cmmcaRdaAggNumMsgProc = _CmmcaRdaAggNumMsgProc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 3, 1, 1),
    _CmmcaRdaAggNumMsgProc_Type()
)
cmmcaRdaAggNumMsgProc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRdaAggNumMsgProc.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRdaAggNumMsgProc.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRdaAggNumMsgProc.setDescription("The number of messages processed since application start time specified by cmmcaStartTime.")
_CmmcaRdaIntNumMsgProc_Type = CounterBasedGauge64
_CmmcaRdaIntNumMsgProc_Object = MibTableColumn
cmmcaRdaIntNumMsgProc = _CmmcaRdaIntNumMsgProc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 3, 1, 2),
    _CmmcaRdaIntNumMsgProc_Type()
)
cmmcaRdaIntNumMsgProc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRdaIntNumMsgProc.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRdaIntNumMsgProc.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRdaIntNumMsgProc.setDescription("The number of messages processed over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRdaAggNumSuccessPresenceNotifications_Type = Counter64
_CmmcaRdaAggNumSuccessPresenceNotifications_Object = MibTableColumn
cmmcaRdaAggNumSuccessPresenceNotifications = _CmmcaRdaAggNumSuccessPresenceNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 3, 1, 3),
    _CmmcaRdaAggNumSuccessPresenceNotifications_Type()
)
cmmcaRdaAggNumSuccessPresenceNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRdaAggNumSuccessPresenceNotifications.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRdaAggNumSuccessPresenceNotifications.setUnits("notifications")
if mibBuilder.loadTexts:
    cmmcaRdaAggNumSuccessPresenceNotifications.setDescription("The number of successful presence notifications since application start time specified by cmmcaStartTime.")
_CmmcaRdaIntNumSuccessPresenceNotifications_Type = CounterBasedGauge64
_CmmcaRdaIntNumSuccessPresenceNotifications_Object = MibTableColumn
cmmcaRdaIntNumSuccessPresenceNotifications = _CmmcaRdaIntNumSuccessPresenceNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 3, 1, 4),
    _CmmcaRdaIntNumSuccessPresenceNotifications_Type()
)
cmmcaRdaIntNumSuccessPresenceNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRdaIntNumSuccessPresenceNotifications.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRdaIntNumSuccessPresenceNotifications.setUnits("notifications")
if mibBuilder.loadTexts:
    cmmcaRdaIntNumSuccessPresenceNotifications.setDescription("The number of successful presence notifications over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRdaRtNumActiveClients_Type = Gauge32
_CmmcaRdaRtNumActiveClients_Object = MibTableColumn
cmmcaRdaRtNumActiveClients = _CmmcaRdaRtNumActiveClients_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 3, 1, 5),
    _CmmcaRdaRtNumActiveClients_Type()
)
cmmcaRdaRtNumActiveClients.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRdaRtNumActiveClients.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRdaRtNumActiveClients.setUnits("clients")
if mibBuilder.loadTexts:
    cmmcaRdaRtNumActiveClients.setDescription("The real time number of active end-user devices that have capability to perform instant message operation.")
_CmmcaRdaRtNumOutStandingOfferTasks_Type = Gauge32
_CmmcaRdaRtNumOutStandingOfferTasks_Object = MibTableColumn
cmmcaRdaRtNumOutStandingOfferTasks = _CmmcaRdaRtNumOutStandingOfferTasks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 3, 1, 6),
    _CmmcaRdaRtNumOutStandingOfferTasks_Type()
)
cmmcaRdaRtNumOutStandingOfferTasks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRdaRtNumOutStandingOfferTasks.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRdaRtNumOutStandingOfferTasks.setUnits("tasks")
if mibBuilder.loadTexts:
    cmmcaRdaRtNumOutStandingOfferTasks.setDescription("The real time number of outstanding offertasks to be processed.")
_CmmcaRdaAggNumUnSuccessPresenceNotifications_Type = Counter64
_CmmcaRdaAggNumUnSuccessPresenceNotifications_Object = MibTableColumn
cmmcaRdaAggNumUnSuccessPresenceNotifications = _CmmcaRdaAggNumUnSuccessPresenceNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 3, 1, 7),
    _CmmcaRdaAggNumUnSuccessPresenceNotifications_Type()
)
cmmcaRdaAggNumUnSuccessPresenceNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRdaAggNumUnSuccessPresenceNotifications.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRdaAggNumUnSuccessPresenceNotifications.setUnits("notifications")
if mibBuilder.loadTexts:
    cmmcaRdaAggNumUnSuccessPresenceNotifications.setDescription("The number of unsuccessful presence notifications since application start time specified by cmmcaStartTime.")
_CmmcaRdaIntNumUnSuccessPresenceNotifications_Type = CounterBasedGauge64
_CmmcaRdaIntNumUnSuccessPresenceNotifications_Object = MibTableColumn
cmmcaRdaIntNumUnSuccessPresenceNotifications = _CmmcaRdaIntNumUnSuccessPresenceNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 3, 1, 8),
    _CmmcaRdaIntNumUnSuccessPresenceNotifications_Type()
)
cmmcaRdaIntNumUnSuccessPresenceNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRdaIntNumUnSuccessPresenceNotifications.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRdaIntNumUnSuccessPresenceNotifications.setUnits("notifications")
if mibBuilder.loadTexts:
    cmmcaRdaIntNumUnSuccessPresenceNotifications.setDescription("The number of unsucessful presence notifications over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRdaRtNumInactiveClients_Type = Gauge32
_CmmcaRdaRtNumInactiveClients_Object = MibTableColumn
cmmcaRdaRtNumInactiveClients = _CmmcaRdaRtNumInactiveClients_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 3, 1, 9),
    _CmmcaRdaRtNumInactiveClients_Type()
)
cmmcaRdaRtNumInactiveClients.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRdaRtNumInactiveClients.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRdaRtNumInactiveClients.setUnits("clients")
if mibBuilder.loadTexts:
    cmmcaRdaRtNumInactiveClients.setDescription("The real time number of inactive clients.")
_CmmcaBreTable_Object = MibTable
cmmcaBreTable = _CmmcaBreTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4)
)
if mibBuilder.loadTexts:
    cmmcaBreTable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreTable.setDescription("This table describes the Business Rules Engine (BRE) services configured on this Device. The Business Rules Engine in MMCA allows customers to define how the system will behave and then execute scripts or business rules at runtime. In Cisco Unified Expert Advisor application, a very limited Business Rules Engine will be needed. It will be required only to run pre-configured basic agent scripts and contact scripts (queue to a given skill group and then connect the call). The following features are required of the BRE: - Start a script - Select a single AQ for a contact to be queued to, or a multiple AQs for a resource to be made available. - Request Resource - Direct Call Control Requests to Client (CM) - Receive and Handle Call Events (leg terminated, etc.) - Receive and change individual agent availability This table has a sparse dependent relationship with Service Table and hence uses its index.")
_CmmcaBreEntry_Object = MibTableRow
cmmcaBreEntry = _CmmcaBreEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1)
)
cmmcaBreEntry.setIndexNames(
    (0, "CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceIndex"),
)
if mibBuilder.loadTexts:
    cmmcaBreEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreEntry.setDescription("Each Entry represents a configured BRE service. The cmmcaServiceTable index indexes this table.")
_CmmcaBreAggLoadedScripts_Type = Counter32
_CmmcaBreAggLoadedScripts_Object = MibTableColumn
cmmcaBreAggLoadedScripts = _CmmcaBreAggLoadedScripts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 1),
    _CmmcaBreAggLoadedScripts_Type()
)
cmmcaBreAggLoadedScripts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreAggLoadedScripts.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreAggLoadedScripts.setUnits("scripts")
if mibBuilder.loadTexts:
    cmmcaBreAggLoadedScripts.setDescription("The total number of scripts loaded by the BRE.")
_CmmcaBreAggDistinctScripts_Type = Counter32
_CmmcaBreAggDistinctScripts_Object = MibTableColumn
cmmcaBreAggDistinctScripts = _CmmcaBreAggDistinctScripts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 2),
    _CmmcaBreAggDistinctScripts_Type()
)
cmmcaBreAggDistinctScripts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreAggDistinctScripts.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreAggDistinctScripts.setUnits("scripts")
if mibBuilder.loadTexts:
    cmmcaBreAggDistinctScripts.setDescription("The total number of distinct scripts loaded by the BRE (not including different versions of the same script).")
_CmmcaBreRtActiveScripts_Type = Gauge32
_CmmcaBreRtActiveScripts_Object = MibTableColumn
cmmcaBreRtActiveScripts = _CmmcaBreRtActiveScripts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 3),
    _CmmcaBreRtActiveScripts_Type()
)
cmmcaBreRtActiveScripts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreRtActiveScripts.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreRtActiveScripts.setUnits("scripts")
if mibBuilder.loadTexts:
    cmmcaBreRtActiveScripts.setDescription("The real time number of loaded BRE scripts that are active.")
_CmmcaBreRtCurrentInstances_Type = Gauge32
_CmmcaBreRtCurrentInstances_Object = MibTableColumn
cmmcaBreRtCurrentInstances = _CmmcaBreRtCurrentInstances_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 4),
    _CmmcaBreRtCurrentInstances_Type()
)
cmmcaBreRtCurrentInstances.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreRtCurrentInstances.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreRtCurrentInstances.setUnits("instances")
if mibBuilder.loadTexts:
    cmmcaBreRtCurrentInstances.setDescription("The current number of script instances existing at this moment in time.")
_CmmcaBreAggMaxConcurrentInstances_Type = Counter32
_CmmcaBreAggMaxConcurrentInstances_Object = MibTableColumn
cmmcaBreAggMaxConcurrentInstances = _CmmcaBreAggMaxConcurrentInstances_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 5),
    _CmmcaBreAggMaxConcurrentInstances_Type()
)
cmmcaBreAggMaxConcurrentInstances.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreAggMaxConcurrentInstances.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreAggMaxConcurrentInstances.setUnits("instances")
if mibBuilder.loadTexts:
    cmmcaBreAggMaxConcurrentInstances.setDescription("The maximum number of script instances that existed since application start time specified by cmmcaStartTime.")
_CmmcaBreIntMaxConcurrentInstances_Type = Gauge32
_CmmcaBreIntMaxConcurrentInstances_Object = MibTableColumn
cmmcaBreIntMaxConcurrentInstances = _CmmcaBreIntMaxConcurrentInstances_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 6),
    _CmmcaBreIntMaxConcurrentInstances_Type()
)
cmmcaBreIntMaxConcurrentInstances.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreIntMaxConcurrentInstances.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreIntMaxConcurrentInstances.setUnits("instances")
if mibBuilder.loadTexts:
    cmmcaBreIntMaxConcurrentInstances.setDescription("The maximum number of script instances that existed over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaBreAggMaxConcurrentInstancesDt_Type = DateAndTime
_CmmcaBreAggMaxConcurrentInstancesDt_Object = MibTableColumn
cmmcaBreAggMaxConcurrentInstancesDt = _CmmcaBreAggMaxConcurrentInstancesDt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 7),
    _CmmcaBreAggMaxConcurrentInstancesDt_Type()
)
cmmcaBreAggMaxConcurrentInstancesDt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreAggMaxConcurrentInstancesDt.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreAggMaxConcurrentInstancesDt.setDescription("The timestamp of when the maximum concurrent instances, specified by cmmcaBreAggMaxConcurrentInstances, since application start time (cmmcaStartTime) has occurred.")
_CmmcaBreIntMaxConcurrentInstancesDt_Type = DateAndTime
_CmmcaBreIntMaxConcurrentInstancesDt_Object = MibTableColumn
cmmcaBreIntMaxConcurrentInstancesDt = _CmmcaBreIntMaxConcurrentInstancesDt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 8),
    _CmmcaBreIntMaxConcurrentInstancesDt_Type()
)
cmmcaBreIntMaxConcurrentInstancesDt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreIntMaxConcurrentInstancesDt.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreIntMaxConcurrentInstancesDt.setDescription("The timestamp of when the maximum concurrent instances over the last interval, specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable, has occurred.")
_CmmcaBreAggAvgConcurrentInstances_Type = Gauge32
_CmmcaBreAggAvgConcurrentInstances_Object = MibTableColumn
cmmcaBreAggAvgConcurrentInstances = _CmmcaBreAggAvgConcurrentInstances_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 9),
    _CmmcaBreAggAvgConcurrentInstances_Type()
)
cmmcaBreAggAvgConcurrentInstances.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreAggAvgConcurrentInstances.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreAggAvgConcurrentInstances.setUnits("instances")
if mibBuilder.loadTexts:
    cmmcaBreAggAvgConcurrentInstances.setDescription("The average number of instances being worked on by the BRE since application start time specified by cmmcaStartTime.")
_CmmcaBreIntAvgConcurrentInstances_Type = Gauge32
_CmmcaBreIntAvgConcurrentInstances_Object = MibTableColumn
cmmcaBreIntAvgConcurrentInstances = _CmmcaBreIntAvgConcurrentInstances_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 10),
    _CmmcaBreIntAvgConcurrentInstances_Type()
)
cmmcaBreIntAvgConcurrentInstances.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreIntAvgConcurrentInstances.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreIntAvgConcurrentInstances.setUnits("instances")
if mibBuilder.loadTexts:
    cmmcaBreIntAvgConcurrentInstances.setDescription("The average number of instances being worked on by the BRE over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaBreAggTotalInstanceInitiations_Type = Counter64
_CmmcaBreAggTotalInstanceInitiations_Object = MibTableColumn
cmmcaBreAggTotalInstanceInitiations = _CmmcaBreAggTotalInstanceInitiations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 11),
    _CmmcaBreAggTotalInstanceInitiations_Type()
)
cmmcaBreAggTotalInstanceInitiations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalInstanceInitiations.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalInstanceInitiations.setUnits("initiations")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalInstanceInitiations.setDescription("The total number of script instances created since application start time specified by cmmcaStartTime.")
_CmmcaBreIntTotalInstanceInitiations_Type = CounterBasedGauge64
_CmmcaBreIntTotalInstanceInitiations_Object = MibTableColumn
cmmcaBreIntTotalInstanceInitiations = _CmmcaBreIntTotalInstanceInitiations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 12),
    _CmmcaBreIntTotalInstanceInitiations_Type()
)
cmmcaBreIntTotalInstanceInitiations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalInstanceInitiations.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalInstanceInitiations.setUnits("initiations")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalInstanceInitiations.setDescription("The total number of script instances created over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaBreAggTotalContactInstanceInitiations_Type = Counter64
_CmmcaBreAggTotalContactInstanceInitiations_Object = MibTableColumn
cmmcaBreAggTotalContactInstanceInitiations = _CmmcaBreAggTotalContactInstanceInitiations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 13),
    _CmmcaBreAggTotalContactInstanceInitiations_Type()
)
cmmcaBreAggTotalContactInstanceInitiations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalContactInstanceInitiations.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalContactInstanceInitiations.setUnits("initiations")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalContactInstanceInitiations.setDescription("The total number of contact script instances created since application start time specified by cmmcaStartTime.")
_CmmcaBreIntTotalContactInstanceInitiations_Type = CounterBasedGauge64
_CmmcaBreIntTotalContactInstanceInitiations_Object = MibTableColumn
cmmcaBreIntTotalContactInstanceInitiations = _CmmcaBreIntTotalContactInstanceInitiations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 14),
    _CmmcaBreIntTotalContactInstanceInitiations_Type()
)
cmmcaBreIntTotalContactInstanceInitiations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalContactInstanceInitiations.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalContactInstanceInitiations.setUnits("initiations")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalContactInstanceInitiations.setDescription("The total number of contact script instances created over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaBreAggTotalResourceInstanceInitiations_Type = Counter64
_CmmcaBreAggTotalResourceInstanceInitiations_Object = MibTableColumn
cmmcaBreAggTotalResourceInstanceInitiations = _CmmcaBreAggTotalResourceInstanceInitiations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 15),
    _CmmcaBreAggTotalResourceInstanceInitiations_Type()
)
cmmcaBreAggTotalResourceInstanceInitiations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalResourceInstanceInitiations.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalResourceInstanceInitiations.setUnits("initiations")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalResourceInstanceInitiations.setDescription("The total number of resource script instances created since application start time specified by cmmcaStartTime.")
_CmmcaBreIntTotalResourceInstanceInitiations_Type = CounterBasedGauge64
_CmmcaBreIntTotalResourceInstanceInitiations_Object = MibTableColumn
cmmcaBreIntTotalResourceInstanceInitiations = _CmmcaBreIntTotalResourceInstanceInitiations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 16),
    _CmmcaBreIntTotalResourceInstanceInitiations_Type()
)
cmmcaBreIntTotalResourceInstanceInitiations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalResourceInstanceInitiations.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalResourceInstanceInitiations.setUnits("initiations")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalResourceInstanceInitiations.setDescription("The total number of resource script instances created over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaBreAggTotalInstanceTerminations_Type = Counter64
_CmmcaBreAggTotalInstanceTerminations_Object = MibTableColumn
cmmcaBreAggTotalInstanceTerminations = _CmmcaBreAggTotalInstanceTerminations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 17),
    _CmmcaBreAggTotalInstanceTerminations_Type()
)
cmmcaBreAggTotalInstanceTerminations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalInstanceTerminations.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalInstanceTerminations.setUnits("terminations")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalInstanceTerminations.setDescription("The total number of script instances terminated since application start time specified by cmmcaStartTime.")
_CmmcaBreIntTotalInstanceTerminations_Type = CounterBasedGauge64
_CmmcaBreIntTotalInstanceTerminations_Object = MibTableColumn
cmmcaBreIntTotalInstanceTerminations = _CmmcaBreIntTotalInstanceTerminations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 18),
    _CmmcaBreIntTotalInstanceTerminations_Type()
)
cmmcaBreIntTotalInstanceTerminations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalInstanceTerminations.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalInstanceTerminations.setUnits("terminations")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalInstanceTerminations.setDescription("The total number of script instances terminated over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaBreAggTotalContactInstanceTerminations_Type = Counter64
_CmmcaBreAggTotalContactInstanceTerminations_Object = MibTableColumn
cmmcaBreAggTotalContactInstanceTerminations = _CmmcaBreAggTotalContactInstanceTerminations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 19),
    _CmmcaBreAggTotalContactInstanceTerminations_Type()
)
cmmcaBreAggTotalContactInstanceTerminations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalContactInstanceTerminations.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalContactInstanceTerminations.setUnits("terminations")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalContactInstanceTerminations.setDescription("The total number of contact script instances terminated since application start time specified by cmmcaStartTime.")
_CmmcaBreIntTotalContactInstanceTerminations_Type = CounterBasedGauge64
_CmmcaBreIntTotalContactInstanceTerminations_Object = MibTableColumn
cmmcaBreIntTotalContactInstanceTerminations = _CmmcaBreIntTotalContactInstanceTerminations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 20),
    _CmmcaBreIntTotalContactInstanceTerminations_Type()
)
cmmcaBreIntTotalContactInstanceTerminations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalContactInstanceTerminations.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalContactInstanceTerminations.setUnits("terminations")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalContactInstanceTerminations.setDescription("The total number of contact script instances terminated over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaBreAggTotalResourceInstanceTerminations_Type = Counter64
_CmmcaBreAggTotalResourceInstanceTerminations_Object = MibTableColumn
cmmcaBreAggTotalResourceInstanceTerminations = _CmmcaBreAggTotalResourceInstanceTerminations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 21),
    _CmmcaBreAggTotalResourceInstanceTerminations_Type()
)
cmmcaBreAggTotalResourceInstanceTerminations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalResourceInstanceTerminations.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalResourceInstanceTerminations.setUnits("terminations")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalResourceInstanceTerminations.setDescription("The total number of resource script instances terminated since application start time specified by cmmcaStartTime.")
_CmmcaBreIntTotalResourceInstanceTerminations_Type = CounterBasedGauge64
_CmmcaBreIntTotalResourceInstanceTerminations_Object = MibTableColumn
cmmcaBreIntTotalResourceInstanceTerminations = _CmmcaBreIntTotalResourceInstanceTerminations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 22),
    _CmmcaBreIntTotalResourceInstanceTerminations_Type()
)
cmmcaBreIntTotalResourceInstanceTerminations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalResourceInstanceTerminations.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalResourceInstanceTerminations.setUnits("terminations")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalResourceInstanceTerminations.setDescription("The total number of resource script instances terminated over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaBreAggTotalAbnormalEndings_Type = Counter64
_CmmcaBreAggTotalAbnormalEndings_Object = MibTableColumn
cmmcaBreAggTotalAbnormalEndings = _CmmcaBreAggTotalAbnormalEndings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 23),
    _CmmcaBreAggTotalAbnormalEndings_Type()
)
cmmcaBreAggTotalAbnormalEndings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalAbnormalEndings.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalAbnormalEndings.setUnits("endings")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalAbnormalEndings.setDescription("The total number of script instances that ended abnormally since application start time specified by cmmcaStartTime.")
_CmmcaBreIntTotalAbnormalEndings_Type = CounterBasedGauge64
_CmmcaBreIntTotalAbnormalEndings_Object = MibTableColumn
cmmcaBreIntTotalAbnormalEndings = _CmmcaBreIntTotalAbnormalEndings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 24),
    _CmmcaBreIntTotalAbnormalEndings_Type()
)
cmmcaBreIntTotalAbnormalEndings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalAbnormalEndings.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalAbnormalEndings.setUnits("endings")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalAbnormalEndings.setDescription("The total number of script instances that ended abnormally over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaBreAggTotalAbnormalContactEndings_Type = Counter64
_CmmcaBreAggTotalAbnormalContactEndings_Object = MibTableColumn
cmmcaBreAggTotalAbnormalContactEndings = _CmmcaBreAggTotalAbnormalContactEndings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 25),
    _CmmcaBreAggTotalAbnormalContactEndings_Type()
)
cmmcaBreAggTotalAbnormalContactEndings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalAbnormalContactEndings.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalAbnormalContactEndings.setUnits("endings")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalAbnormalContactEndings.setDescription("The total number of contact script instances that ended abnormally since application start time specified by cmmcaStartTime.")
_CmmcaBreIntTotalAbnormalContactEndings_Type = CounterBasedGauge64
_CmmcaBreIntTotalAbnormalContactEndings_Object = MibTableColumn
cmmcaBreIntTotalAbnormalContactEndings = _CmmcaBreIntTotalAbnormalContactEndings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 26),
    _CmmcaBreIntTotalAbnormalContactEndings_Type()
)
cmmcaBreIntTotalAbnormalContactEndings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalAbnormalContactEndings.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalAbnormalContactEndings.setUnits("endings")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalAbnormalContactEndings.setDescription("The total number of contact script instances that ended abnormally over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaBreAggTotalAbnormalResourceEndings_Type = Counter64
_CmmcaBreAggTotalAbnormalResourceEndings_Object = MibTableColumn
cmmcaBreAggTotalAbnormalResourceEndings = _CmmcaBreAggTotalAbnormalResourceEndings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 27),
    _CmmcaBreAggTotalAbnormalResourceEndings_Type()
)
cmmcaBreAggTotalAbnormalResourceEndings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalAbnormalResourceEndings.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalAbnormalResourceEndings.setUnits("endings")
if mibBuilder.loadTexts:
    cmmcaBreAggTotalAbnormalResourceEndings.setDescription("The total number of resource script instances that ended abnormally since application start time specified by cmmcaStartTime.")
_CmmcaBreIntTotalAbnormalResourceEndings_Type = CounterBasedGauge64
_CmmcaBreIntTotalAbnormalResourceEndings_Object = MibTableColumn
cmmcaBreIntTotalAbnormalResourceEndings = _CmmcaBreIntTotalAbnormalResourceEndings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 4, 1, 28),
    _CmmcaBreIntTotalAbnormalResourceEndings_Type()
)
cmmcaBreIntTotalAbnormalResourceEndings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalAbnormalResourceEndings.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalAbnormalResourceEndings.setUnits("endings")
if mibBuilder.loadTexts:
    cmmcaBreIntTotalAbnormalResourceEndings.setDescription("The total number of resource script instances that ended abnormally over the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaWaTable_Object = MibTable
cmmcaWaTable = _CmmcaWaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5)
)
if mibBuilder.loadTexts:
    cmmcaWaTable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaTable.setDescription("This table lists the Work Assigner(WA) Service instances configured on this Device. The Work Assigner is responsible for matching Contacts that need Resources with Resources that need Contacts. The scope of a single work assigner defines a Routing Domain. A Routing Domain is a set of Contacts and a set of Resources that can be assigned to each other. This means that the size of a routing domain is constrained by how scalable a Work Assigner can be. Because of this, the Work Assigner tries to be as streamlined as possible and delegate all logic that deals with the scope of an individual resource or individual contact to the RM or the CM. Work Assigner is not the only interface that is used to communicate between the RM and the CM, it merely provides the initial assignment between the two , much in the same manner as a SIP connects two endpoints, and then gets out of the call. The Work Assigner also includes the logic to execute advanced routing features (such as resume routing, spatial routing, etc). This table has a sparse dependent relationship with cmmcaServiceTable and hence is indexed by cmmcaServiceIndex.")
_CmmcaWaEntry_Object = MibTableRow
cmmcaWaEntry = _CmmcaWaEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1)
)
cmmcaWaEntry.setIndexNames(
    (0, "CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceIndex"),
)
if mibBuilder.loadTexts:
    cmmcaWaEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaEntry.setDescription("Each Entry represents a configured WA service. The index in cmmcaServiceTable is used to index this table too.")
_CmmcaWaRtAssignmentQueCount_Type = Gauge32
_CmmcaWaRtAssignmentQueCount_Object = MibTableColumn
cmmcaWaRtAssignmentQueCount = _CmmcaWaRtAssignmentQueCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 1),
    _CmmcaWaRtAssignmentQueCount_Type()
)
cmmcaWaRtAssignmentQueCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtAssignmentQueCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtAssignmentQueCount.setUnits("none")
if mibBuilder.loadTexts:
    cmmcaWaRtAssignmentQueCount.setDescription("The real time number of Assignment Queues configured.")
_CmmcaWaRtAttributeDefCount_Type = Gauge32
_CmmcaWaRtAttributeDefCount_Object = MibTableColumn
cmmcaWaRtAttributeDefCount = _CmmcaWaRtAttributeDefCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 2),
    _CmmcaWaRtAttributeDefCount_Type()
)
cmmcaWaRtAttributeDefCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtAttributeDefCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtAttributeDefCount.setUnits("none")
if mibBuilder.loadTexts:
    cmmcaWaRtAttributeDefCount.setDescription("The real time number of Attribute definitions configured.")
_CmmcaWaRtSelectionStrategyCount_Type = Gauge32
_CmmcaWaRtSelectionStrategyCount_Object = MibTableColumn
cmmcaWaRtSelectionStrategyCount = _CmmcaWaRtSelectionStrategyCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 3),
    _CmmcaWaRtSelectionStrategyCount_Type()
)
cmmcaWaRtSelectionStrategyCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtSelectionStrategyCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtSelectionStrategyCount.setUnits("none")
if mibBuilder.loadTexts:
    cmmcaWaRtSelectionStrategyCount.setDescription("The real time number of selection strategies configured.")
_CmmcaWaRtSkillCount_Type = Gauge32
_CmmcaWaRtSkillCount_Object = MibTableColumn
cmmcaWaRtSkillCount = _CmmcaWaRtSkillCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 4),
    _CmmcaWaRtSkillCount_Type()
)
cmmcaWaRtSkillCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtSkillCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtSkillCount.setUnits("none")
if mibBuilder.loadTexts:
    cmmcaWaRtSkillCount.setDescription("The real time number of skills configured.")
_CmmcaWaAggTotalConfigErrors_Type = Counter64
_CmmcaWaAggTotalConfigErrors_Object = MibTableColumn
cmmcaWaAggTotalConfigErrors = _CmmcaWaAggTotalConfigErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 5),
    _CmmcaWaAggTotalConfigErrors_Type()
)
cmmcaWaAggTotalConfigErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggTotalConfigErrors.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggTotalConfigErrors.setUnits("none")
if mibBuilder.loadTexts:
    cmmcaWaAggTotalConfigErrors.setDescription("The real time number of errors processing config messages.")
_CmmcaWaAggCancelResourceRequestReceived_Type = Counter64
_CmmcaWaAggCancelResourceRequestReceived_Object = MibTableColumn
cmmcaWaAggCancelResourceRequestReceived = _CmmcaWaAggCancelResourceRequestReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 6),
    _CmmcaWaAggCancelResourceRequestReceived_Type()
)
cmmcaWaAggCancelResourceRequestReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggCancelResourceRequestReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggCancelResourceRequestReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggCancelResourceRequestReceived.setDescription("The total number of CancelResourceRequest messages received since application start time specified by cmmcaStartTime.")
_CmmcaWaAggResourceRequestReceived_Type = Counter64
_CmmcaWaAggResourceRequestReceived_Object = MibTableColumn
cmmcaWaAggResourceRequestReceived = _CmmcaWaAggResourceRequestReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 7),
    _CmmcaWaAggResourceRequestReceived_Type()
)
cmmcaWaAggResourceRequestReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggResourceRequestReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggResourceRequestReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggResourceRequestReceived.setDescription("The total number of ResourceRequest messages received since application start time specified by cmmcaStartTime.")
_CmmcaWaAggResourceResponseSent_Type = Counter64
_CmmcaWaAggResourceResponseSent_Object = MibTableColumn
cmmcaWaAggResourceResponseSent = _CmmcaWaAggResourceResponseSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 8),
    _CmmcaWaAggResourceResponseSent_Type()
)
cmmcaWaAggResourceResponseSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggResourceResponseSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggResourceResponseSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggResourceResponseSent.setDescription("The total number of ResourceResponse messages sent since application start time specified by cmmcaStartTime.")
_CmmcaWaAggCancelWorkRequestReceived_Type = Counter64
_CmmcaWaAggCancelWorkRequestReceived_Object = MibTableColumn
cmmcaWaAggCancelWorkRequestReceived = _CmmcaWaAggCancelWorkRequestReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 9),
    _CmmcaWaAggCancelWorkRequestReceived_Type()
)
cmmcaWaAggCancelWorkRequestReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggCancelWorkRequestReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggCancelWorkRequestReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggCancelWorkRequestReceived.setDescription("The total number of CancelWorkRequest messages received since application start time specified by cmmcaStartTime.")
_CmmcaWaAggOfferTaskAcceptedSent_Type = Counter64
_CmmcaWaAggOfferTaskAcceptedSent_Object = MibTableColumn
cmmcaWaAggOfferTaskAcceptedSent = _CmmcaWaAggOfferTaskAcceptedSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 10),
    _CmmcaWaAggOfferTaskAcceptedSent_Type()
)
cmmcaWaAggOfferTaskAcceptedSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggOfferTaskAcceptedSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggOfferTaskAcceptedSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggOfferTaskAcceptedSent.setDescription("The total mumber of OfferTaskAccept messages sent since application start time specified by cmmcaStartTime.")
_CmmcaWaAggOfferTaskCancelledSent_Type = Counter64
_CmmcaWaAggOfferTaskCancelledSent_Object = MibTableColumn
cmmcaWaAggOfferTaskCancelledSent = _CmmcaWaAggOfferTaskCancelledSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 11),
    _CmmcaWaAggOfferTaskCancelledSent_Type()
)
cmmcaWaAggOfferTaskCancelledSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggOfferTaskCancelledSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggOfferTaskCancelledSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggOfferTaskCancelledSent.setDescription("The total number of OfferTaskCancelled messages sent since application start time specified by cmmcaStartTime.")
_CmmcaWaAggOfferTaskResponseReceived_Type = Counter64
_CmmcaWaAggOfferTaskResponseReceived_Object = MibTableColumn
cmmcaWaAggOfferTaskResponseReceived = _CmmcaWaAggOfferTaskResponseReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 12),
    _CmmcaWaAggOfferTaskResponseReceived_Type()
)
cmmcaWaAggOfferTaskResponseReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggOfferTaskResponseReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggOfferTaskResponseReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggOfferTaskResponseReceived.setDescription("The total number of OfferTaskResponse messages received since application start time specified by cmmcaStartTime.")
_CmmcaWaAggOfferTaskSent_Type = Counter64
_CmmcaWaAggOfferTaskSent_Object = MibTableColumn
cmmcaWaAggOfferTaskSent = _CmmcaWaAggOfferTaskSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 13),
    _CmmcaWaAggOfferTaskSent_Type()
)
cmmcaWaAggOfferTaskSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggOfferTaskSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggOfferTaskSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggOfferTaskSent.setDescription("The total number of OfferTask messages sent since application start time specified by cmmcaStartTime.")
_CmmcaWaAggResyncResourceResponseAckSent_Type = Counter64
_CmmcaWaAggResyncResourceResponseAckSent_Object = MibTableColumn
cmmcaWaAggResyncResourceResponseAckSent = _CmmcaWaAggResyncResourceResponseAckSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 14),
    _CmmcaWaAggResyncResourceResponseAckSent_Type()
)
cmmcaWaAggResyncResourceResponseAckSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggResyncResourceResponseAckSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggResyncResourceResponseAckSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggResyncResourceResponseAckSent.setDescription("The total number of ResyncResourceResponseAcknowledgement messages sent since application start time specified by cmmcaStartTime.")
_CmmcaWaAggResyncResourceResponseReceived_Type = Counter64
_CmmcaWaAggResyncResourceResponseReceived_Object = MibTableColumn
cmmcaWaAggResyncResourceResponseReceived = _CmmcaWaAggResyncResourceResponseReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 15),
    _CmmcaWaAggResyncResourceResponseReceived_Type()
)
cmmcaWaAggResyncResourceResponseReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggResyncResourceResponseReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggResyncResourceResponseReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggResyncResourceResponseReceived.setDescription("The total number of ResyncResourceResponse received since application start time specified by cmmcaStartTime.")
_CmmcaWaAggResyncResourceSent_Type = Counter64
_CmmcaWaAggResyncResourceSent_Object = MibTableColumn
cmmcaWaAggResyncResourceSent = _CmmcaWaAggResyncResourceSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 16),
    _CmmcaWaAggResyncResourceSent_Type()
)
cmmcaWaAggResyncResourceSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggResyncResourceSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggResyncResourceSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggResyncResourceSent.setDescription("The total number of ResyncResource messages sent since application start time specified by cmmcaStartTime.")
_CmmcaWaAggWorkRequestReceived_Type = Counter64
_CmmcaWaAggWorkRequestReceived_Object = MibTableColumn
cmmcaWaAggWorkRequestReceived = _CmmcaWaAggWorkRequestReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 17),
    _CmmcaWaAggWorkRequestReceived_Type()
)
cmmcaWaAggWorkRequestReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggWorkRequestReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggWorkRequestReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggWorkRequestReceived.setDescription("The total number of WorkRequest messages Received since application start time specified by cmmcaStartTime.")
_CmmcaWaAggQueueEventSent_Type = Counter64
_CmmcaWaAggQueueEventSent_Object = MibTableColumn
cmmcaWaAggQueueEventSent = _CmmcaWaAggQueueEventSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 18),
    _CmmcaWaAggQueueEventSent_Type()
)
cmmcaWaAggQueueEventSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggQueueEventSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggQueueEventSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggQueueEventSent.setDescription("The total number of QueueEvent messages sent since application start time specified by cmmcaStartTime.")
_CmmcaWaAggWorkRequestCanceledSent_Type = Counter64
_CmmcaWaAggWorkRequestCanceledSent_Object = MibTableColumn
cmmcaWaAggWorkRequestCanceledSent = _CmmcaWaAggWorkRequestCanceledSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 19),
    _CmmcaWaAggWorkRequestCanceledSent_Type()
)
cmmcaWaAggWorkRequestCanceledSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggWorkRequestCanceledSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggWorkRequestCanceledSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggWorkRequestCanceledSent.setDescription("The total number of WorkRequestCanceled messages sent since application start time specified by cmmcaStartTime.")
_CmmcaWaAggWRIFailureResponseSent_Type = Counter64
_CmmcaWaAggWRIFailureResponseSent_Object = MibTableColumn
cmmcaWaAggWRIFailureResponseSent = _CmmcaWaAggWRIFailureResponseSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 20),
    _CmmcaWaAggWRIFailureResponseSent_Type()
)
cmmcaWaAggWRIFailureResponseSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggWRIFailureResponseSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggWRIFailureResponseSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggWRIFailureResponseSent.setDescription("The total number of WRIFailureResponse messages sent since application start time specified by cmmcaStartTime.")
_CmmcaWaAggRRIFailureResponseSent_Type = Counter64
_CmmcaWaAggRRIFailureResponseSent_Object = MibTableColumn
cmmcaWaAggRRIFailureResponseSent = _CmmcaWaAggRRIFailureResponseSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 21),
    _CmmcaWaAggRRIFailureResponseSent_Type()
)
cmmcaWaAggRRIFailureResponseSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggRRIFailureResponseSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggRRIFailureResponseSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggRRIFailureResponseSent.setDescription("The total number of RRIFailureResponseSent messages sent since application start time specified by cmmcaStartTime.")
_CmmcaWaAggResourceResponseCanceledSent_Type = Counter64
_CmmcaWaAggResourceResponseCanceledSent_Object = MibTableColumn
cmmcaWaAggResourceResponseCanceledSent = _CmmcaWaAggResourceResponseCanceledSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 22),
    _CmmcaWaAggResourceResponseCanceledSent_Type()
)
cmmcaWaAggResourceResponseCanceledSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggResourceResponseCanceledSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggResourceResponseCanceledSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggResourceResponseCanceledSent.setDescription("The total number of ResourceResponseCanceled messages sent since boot time.")
_CmmcaWaAggCancelQueueEventSent_Type = Counter64
_CmmcaWaAggCancelQueueEventSent_Object = MibTableColumn
cmmcaWaAggCancelQueueEventSent = _CmmcaWaAggCancelQueueEventSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 23),
    _CmmcaWaAggCancelQueueEventSent_Type()
)
cmmcaWaAggCancelQueueEventSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggCancelQueueEventSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggCancelQueueEventSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggCancelQueueEventSent.setDescription("The total number of CancelQueueEvent messages sent since application start time specified by cmmcaStartTime.")
_CmmcaWaAggMessageSentError_Type = Counter64
_CmmcaWaAggMessageSentError_Object = MibTableColumn
cmmcaWaAggMessageSentError = _CmmcaWaAggMessageSentError_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 24),
    _CmmcaWaAggMessageSentError_Type()
)
cmmcaWaAggMessageSentError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaAggMessageSentError.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaAggMessageSentError.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaWaAggMessageSentError.setDescription("The total number of times messages could not be sent since application start time specified by cmmcaStartTime.")
_CmmcaWaRtResourceCriteriaCount_Type = Gauge32
_CmmcaWaRtResourceCriteriaCount_Object = MibTableColumn
cmmcaWaRtResourceCriteriaCount = _CmmcaWaRtResourceCriteriaCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 25),
    _CmmcaWaRtResourceCriteriaCount_Type()
)
cmmcaWaRtResourceCriteriaCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtResourceCriteriaCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtResourceCriteriaCount.setUnits("criteria")
if mibBuilder.loadTexts:
    cmmcaWaRtResourceCriteriaCount.setDescription("The real time number of resource criteria configured.")
_CmmcaWaRtSelectionStrategyAttrCount_Type = Gauge32
_CmmcaWaRtSelectionStrategyAttrCount_Object = MibTableColumn
cmmcaWaRtSelectionStrategyAttrCount = _CmmcaWaRtSelectionStrategyAttrCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 26),
    _CmmcaWaRtSelectionStrategyAttrCount_Type()
)
cmmcaWaRtSelectionStrategyAttrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtSelectionStrategyAttrCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtSelectionStrategyAttrCount.setUnits("attributes")
if mibBuilder.loadTexts:
    cmmcaWaRtSelectionStrategyAttrCount.setDescription("The real time number of selection strategy attributes configured.")
_CmmcaWaRtAttributeCriteriaCount_Type = Gauge32
_CmmcaWaRtAttributeCriteriaCount_Object = MibTableColumn
cmmcaWaRtAttributeCriteriaCount = _CmmcaWaRtAttributeCriteriaCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 27),
    _CmmcaWaRtAttributeCriteriaCount_Type()
)
cmmcaWaRtAttributeCriteriaCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtAttributeCriteriaCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtAttributeCriteriaCount.setUnits("criteria")
if mibBuilder.loadTexts:
    cmmcaWaRtAttributeCriteriaCount.setDescription("The real time number of attribute criteria configured.")
_CmmcaWaRtResourceCount_Type = Gauge32
_CmmcaWaRtResourceCount_Object = MibTableColumn
cmmcaWaRtResourceCount = _CmmcaWaRtResourceCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 28),
    _CmmcaWaRtResourceCount_Type()
)
cmmcaWaRtResourceCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtResourceCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtResourceCount.setUnits("resources")
if mibBuilder.loadTexts:
    cmmcaWaRtResourceCount.setDescription("The real time number of resources configured.")
_CmmcaWaRtAttributeValueCount_Type = Gauge32
_CmmcaWaRtAttributeValueCount_Object = MibTableColumn
cmmcaWaRtAttributeValueCount = _CmmcaWaRtAttributeValueCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 29),
    _CmmcaWaRtAttributeValueCount_Type()
)
cmmcaWaRtAttributeValueCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtAttributeValueCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtAttributeValueCount.setUnits("values")
if mibBuilder.loadTexts:
    cmmcaWaRtAttributeValueCount.setDescription("The real time number of attribute values configured.")
_CmmcaWaRtSkillCompetencyCount_Type = Gauge32
_CmmcaWaRtSkillCompetencyCount_Object = MibTableColumn
cmmcaWaRtSkillCompetencyCount = _CmmcaWaRtSkillCompetencyCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 30),
    _CmmcaWaRtSkillCompetencyCount_Type()
)
cmmcaWaRtSkillCompetencyCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtSkillCompetencyCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtSkillCompetencyCount.setUnits("competencies")
if mibBuilder.loadTexts:
    cmmcaWaRtSkillCompetencyCount.setDescription("The real time number of skill competencies configured.")
_CmmcaWaRtResourceMemberCount_Type = Gauge32
_CmmcaWaRtResourceMemberCount_Object = MibTableColumn
cmmcaWaRtResourceMemberCount = _CmmcaWaRtResourceMemberCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 31),
    _CmmcaWaRtResourceMemberCount_Type()
)
cmmcaWaRtResourceMemberCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtResourceMemberCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtResourceMemberCount.setUnits("members")
if mibBuilder.loadTexts:
    cmmcaWaRtResourceMemberCount.setDescription("The real time number of resource members configured.")
_CmmcaWaRtTotalResourceCount_Type = Gauge32
_CmmcaWaRtTotalResourceCount_Object = MibTableColumn
cmmcaWaRtTotalResourceCount = _CmmcaWaRtTotalResourceCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 32),
    _CmmcaWaRtTotalResourceCount_Type()
)
cmmcaWaRtTotalResourceCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtTotalResourceCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtTotalResourceCount.setUnits("resources")
if mibBuilder.loadTexts:
    cmmcaWaRtTotalResourceCount.setDescription("The real time number of known total resources.")
_CmmcaWaRtTotalContactCount_Type = Gauge32
_CmmcaWaRtTotalContactCount_Object = MibTableColumn
cmmcaWaRtTotalContactCount = _CmmcaWaRtTotalContactCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 33),
    _CmmcaWaRtTotalContactCount_Type()
)
cmmcaWaRtTotalContactCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtTotalContactCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtTotalContactCount.setUnits("contacts")
if mibBuilder.loadTexts:
    cmmcaWaRtTotalContactCount.setDescription("The real time number of total known total contacts.")
_CmmcaWaRtTotalResourceManagerCount_Type = Gauge32
_CmmcaWaRtTotalResourceManagerCount_Object = MibTableColumn
cmmcaWaRtTotalResourceManagerCount = _CmmcaWaRtTotalResourceManagerCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 34),
    _CmmcaWaRtTotalResourceManagerCount_Type()
)
cmmcaWaRtTotalResourceManagerCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtTotalResourceManagerCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtTotalResourceManagerCount.setUnits("services")
if mibBuilder.loadTexts:
    cmmcaWaRtTotalResourceManagerCount.setDescription("The real time number of known resource manager services.")
_CmmcaWaRtTotalContactManagerCount_Type = Gauge32
_CmmcaWaRtTotalContactManagerCount_Object = MibTableColumn
cmmcaWaRtTotalContactManagerCount = _CmmcaWaRtTotalContactManagerCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 5, 1, 35),
    _CmmcaWaRtTotalContactManagerCount_Type()
)
cmmcaWaRtTotalContactManagerCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaWaRtTotalContactManagerCount.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaRtTotalContactManagerCount.setUnits("services")
if mibBuilder.loadTexts:
    cmmcaWaRtTotalContactManagerCount.setDescription("The real time number of known contact manager services.")
_CmmcaMpaTable_Object = MibTable
cmmcaMpaTable = _CmmcaMpaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6)
)
if mibBuilder.loadTexts:
    cmmcaMpaTable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaTable.setDescription("This table describes MPA services configured on this Device. The Media Platform Adapter is a media platform for SIP calls: - SIP Back to Back User Agent (B2BUA), providing basic 3rd party call control and endpoint functions to its clients (RM, CM, RDA). - Used by both RM and CM for handling calls. A single Media Platform Interface(MPI) can support multiple clients (such as a RM, a CM and a RDA), SIP based MPIs will always be co-located with its clients. This table has a sparse dependent relationship with cmmcaServiceTable and hence uses its index.")
_CmmcaMpaEntry_Object = MibTableRow
cmmcaMpaEntry = _CmmcaMpaEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1)
)
cmmcaMpaEntry.setIndexNames(
    (0, "CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceIndex"),
)
if mibBuilder.loadTexts:
    cmmcaMpaEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaEntry.setDescription("Each Entry represents a configured MPA service. Each entry is indexed by the index in cmmcaServiceTable.")
_CmmcaMpaAggNewCalls_Type = Counter64
_CmmcaMpaAggNewCalls_Object = MibTableColumn
cmmcaMpaAggNewCalls = _CmmcaMpaAggNewCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 1),
    _CmmcaMpaAggNewCalls_Type()
)
cmmcaMpaAggNewCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggNewCalls.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggNewCalls.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaMpaAggNewCalls.setDescription("The total number of new calls requests received since application start time specified by cmmcaStartTime.")
_CmmcaMpaAggConnectsRcv_Type = Counter64
_CmmcaMpaAggConnectsRcv_Object = MibTableColumn
cmmcaMpaAggConnectsRcv = _CmmcaMpaAggConnectsRcv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 2),
    _CmmcaMpaAggConnectsRcv_Type()
)
cmmcaMpaAggConnectsRcv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggConnectsRcv.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggConnectsRcv.setUnits("connects")
if mibBuilder.loadTexts:
    cmmcaMpaAggConnectsRcv.setDescription("The total number of connect attempts since application start time specified by cmmcaStartTime.")
_CmmcaMpaAggAvgLatency_Type = Gauge32
_CmmcaMpaAggAvgLatency_Object = MibTableColumn
cmmcaMpaAggAvgLatency = _CmmcaMpaAggAvgLatency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 3),
    _CmmcaMpaAggAvgLatency_Type()
)
cmmcaMpaAggAvgLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggAvgLatency.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggAvgLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cmmcaMpaAggAvgLatency.setDescription("The average time in milliseconds required to complete a connection.")
_CmmcaMpaAggFailedInvites_Type = Counter64
_CmmcaMpaAggFailedInvites_Object = MibTableColumn
cmmcaMpaAggFailedInvites = _CmmcaMpaAggFailedInvites_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 4),
    _CmmcaMpaAggFailedInvites_Type()
)
cmmcaMpaAggFailedInvites.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggFailedInvites.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggFailedInvites.setUnits("invitations")
if mibBuilder.loadTexts:
    cmmcaMpaAggFailedInvites.setDescription("The total number of failed invitation attempts since application start time specified by cmmcaStartTime.")
_CmmcaMpaAggFailedReinvites_Type = Counter64
_CmmcaMpaAggFailedReinvites_Object = MibTableColumn
cmmcaMpaAggFailedReinvites = _CmmcaMpaAggFailedReinvites_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 5),
    _CmmcaMpaAggFailedReinvites_Type()
)
cmmcaMpaAggFailedReinvites.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggFailedReinvites.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggFailedReinvites.setUnits("invitations")
if mibBuilder.loadTexts:
    cmmcaMpaAggFailedReinvites.setDescription("The total number of failed re-invitation attempts since application start time specified by cmmcaStartTime.")
_CmmcaMpaAggTotalCalls_Type = Counter64
_CmmcaMpaAggTotalCalls_Object = MibTableColumn
cmmcaMpaAggTotalCalls = _CmmcaMpaAggTotalCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 6),
    _CmmcaMpaAggTotalCalls_Type()
)
cmmcaMpaAggTotalCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalCalls.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalCalls.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalCalls.setDescription("The current number of calls into and originating from the MPA.")
_CmmcaMpaRtIncomingCalls_Type = Gauge32
_CmmcaMpaRtIncomingCalls_Object = MibTableColumn
cmmcaMpaRtIncomingCalls = _CmmcaMpaRtIncomingCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 7),
    _CmmcaMpaRtIncomingCalls_Type()
)
cmmcaMpaRtIncomingCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaRtIncomingCalls.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaRtIncomingCalls.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaMpaRtIncomingCalls.setDescription("The current number of Incoming calls.")
_CmmcaMpaRtOutgoingCalls_Type = Gauge32
_CmmcaMpaRtOutgoingCalls_Object = MibTableColumn
cmmcaMpaRtOutgoingCalls = _CmmcaMpaRtOutgoingCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 8),
    _CmmcaMpaRtOutgoingCalls_Type()
)
cmmcaMpaRtOutgoingCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaRtOutgoingCalls.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaRtOutgoingCalls.setUnits("calls")
if mibBuilder.loadTexts:
    cmmcaMpaRtOutgoingCalls.setDescription("The current number of calls originating from the MPA.")
_CmmcaMpaRtActiveClientSessions_Type = Gauge32
_CmmcaMpaRtActiveClientSessions_Object = MibTableColumn
cmmcaMpaRtActiveClientSessions = _CmmcaMpaRtActiveClientSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 9),
    _CmmcaMpaRtActiveClientSessions_Type()
)
cmmcaMpaRtActiveClientSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveClientSessions.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveClientSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveClientSessions.setDescription("The number of currently registered Client Sessions.")
_CmmcaMpaAggTotalClientsRegistered_Type = Counter64
_CmmcaMpaAggTotalClientsRegistered_Object = MibTableColumn
cmmcaMpaAggTotalClientsRegistered = _CmmcaMpaAggTotalClientsRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 10),
    _CmmcaMpaAggTotalClientsRegistered_Type()
)
cmmcaMpaAggTotalClientsRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalClientsRegistered.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalClientsRegistered.setUnits("sessions")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalClientsRegistered.setDescription("The total number of client sessions opened(Including disconnected clients), since application start time specified by cmmcaStartTime.")
_CmmcaMpaAggInstantMessagesSent_Type = Counter64
_CmmcaMpaAggInstantMessagesSent_Object = MibTableColumn
cmmcaMpaAggInstantMessagesSent = _CmmcaMpaAggInstantMessagesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 11),
    _CmmcaMpaAggInstantMessagesSent_Type()
)
cmmcaMpaAggInstantMessagesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggInstantMessagesSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggInstantMessagesSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaMpaAggInstantMessagesSent.setDescription("The total number of instant messages sent since application start time specified by cmmcaStartTime.")
_CmmcaMpaAggInstantMessagesReceived_Type = Counter64
_CmmcaMpaAggInstantMessagesReceived_Object = MibTableColumn
cmmcaMpaAggInstantMessagesReceived = _CmmcaMpaAggInstantMessagesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 12),
    _CmmcaMpaAggInstantMessagesReceived_Type()
)
cmmcaMpaAggInstantMessagesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggInstantMessagesReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggInstantMessagesReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaMpaAggInstantMessagesReceived.setDescription("The total number of instant messages received since application start time specified by cmmcaStartTime.")
_CmmcaMpaAggPresenceUpdatesReceived_Type = Counter64
_CmmcaMpaAggPresenceUpdatesReceived_Object = MibTableColumn
cmmcaMpaAggPresenceUpdatesReceived = _CmmcaMpaAggPresenceUpdatesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 13),
    _CmmcaMpaAggPresenceUpdatesReceived_Type()
)
cmmcaMpaAggPresenceUpdatesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggPresenceUpdatesReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggPresenceUpdatesReceived.setUnits("updates")
if mibBuilder.loadTexts:
    cmmcaMpaAggPresenceUpdatesReceived.setDescription("The total number of presence documents received since application start time specified by cmmcaStartTime.")
_CmmcaMpaAggPresenceUpdatesBytesRcv_Type = Counter64
_CmmcaMpaAggPresenceUpdatesBytesRcv_Object = MibTableColumn
cmmcaMpaAggPresenceUpdatesBytesRcv = _CmmcaMpaAggPresenceUpdatesBytesRcv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 14),
    _CmmcaMpaAggPresenceUpdatesBytesRcv_Type()
)
cmmcaMpaAggPresenceUpdatesBytesRcv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggPresenceUpdatesBytesRcv.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggPresenceUpdatesBytesRcv.setUnits("bytes")
if mibBuilder.loadTexts:
    cmmcaMpaAggPresenceUpdatesBytesRcv.setDescription("Total number of bytes received in presence updates, since application start time specified by cmmcaStartTime.")
_CmmcaMpaRtActiveRegisteredSipAddresses_Type = Gauge32
_CmmcaMpaRtActiveRegisteredSipAddresses_Object = MibTableColumn
cmmcaMpaRtActiveRegisteredSipAddresses = _CmmcaMpaRtActiveRegisteredSipAddresses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 15),
    _CmmcaMpaRtActiveRegisteredSipAddresses_Type()
)
cmmcaMpaRtActiveRegisteredSipAddresses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveRegisteredSipAddresses.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveRegisteredSipAddresses.setUnits("addresses")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveRegisteredSipAddresses.setDescription("The real time number of SIP current registrations to SIP Registrar.")
_CmmcaMpaRtActiveSipControlAddresses_Type = Gauge32
_CmmcaMpaRtActiveSipControlAddresses_Object = MibTableColumn
cmmcaMpaRtActiveSipControlAddresses = _CmmcaMpaRtActiveSipControlAddresses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 16),
    _CmmcaMpaRtActiveSipControlAddresses_Type()
)
cmmcaMpaRtActiveSipControlAddresses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveSipControlAddresses.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveSipControlAddresses.setUnits("addresses")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveSipControlAddresses.setDescription("The real time number of SIP addresses currently registered.")
_CmmcaMpaRtActiveIMAddresses_Type = Gauge32
_CmmcaMpaRtActiveIMAddresses_Object = MibTableColumn
cmmcaMpaRtActiveIMAddresses = _CmmcaMpaRtActiveIMAddresses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 17),
    _CmmcaMpaRtActiveIMAddresses_Type()
)
cmmcaMpaRtActiveIMAddresses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveIMAddresses.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveIMAddresses.setUnits("addresses")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveIMAddresses.setDescription("The real time number of IM addresses currently registered.")
_CmmcaMpaRtActiveMonitoredPresenceAddresses_Type = Gauge32
_CmmcaMpaRtActiveMonitoredPresenceAddresses_Object = MibTableColumn
cmmcaMpaRtActiveMonitoredPresenceAddresses = _CmmcaMpaRtActiveMonitoredPresenceAddresses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 18),
    _CmmcaMpaRtActiveMonitoredPresenceAddresses_Type()
)
cmmcaMpaRtActiveMonitoredPresenceAddresses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveMonitoredPresenceAddresses.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveMonitoredPresenceAddresses.setUnits("addresses")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveMonitoredPresenceAddresses.setDescription("The real time number active presence addresses currently being monitored.")
_CmmcaMpaAggTotalRegisteredSipAddresses_Type = Counter64
_CmmcaMpaAggTotalRegisteredSipAddresses_Object = MibTableColumn
cmmcaMpaAggTotalRegisteredSipAddresses = _CmmcaMpaAggTotalRegisteredSipAddresses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 19),
    _CmmcaMpaAggTotalRegisteredSipAddresses_Type()
)
cmmcaMpaAggTotalRegisteredSipAddresses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalRegisteredSipAddresses.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalRegisteredSipAddresses.setUnits("addresses")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalRegisteredSipAddresses.setDescription("The total number of SIP Registrations to SIP Registrar (Including deregistered ones) since application start time specified by cmmcaStartTime.")
_CmmcaMpaAggTotalSipControlAddressesRegistered_Type = Counter64
_CmmcaMpaAggTotalSipControlAddressesRegistered_Object = MibTableColumn
cmmcaMpaAggTotalSipControlAddressesRegistered = _CmmcaMpaAggTotalSipControlAddressesRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 20),
    _CmmcaMpaAggTotalSipControlAddressesRegistered_Type()
)
cmmcaMpaAggTotalSipControlAddressesRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalSipControlAddressesRegistered.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalSipControlAddressesRegistered.setUnits("addresses")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalSipControlAddressesRegistered.setDescription("The total number of SIP addresses registered(Including deregistered ones) since application start time specified by cmmcaStartTime.")
_CmmcaMpaAggTotalIMAddressesRegistered_Type = Counter64
_CmmcaMpaAggTotalIMAddressesRegistered_Object = MibTableColumn
cmmcaMpaAggTotalIMAddressesRegistered = _CmmcaMpaAggTotalIMAddressesRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 21),
    _CmmcaMpaAggTotalIMAddressesRegistered_Type()
)
cmmcaMpaAggTotalIMAddressesRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalIMAddressesRegistered.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalIMAddressesRegistered.setUnits("addresses")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalIMAddressesRegistered.setDescription("The total number of IM addresses registered(Including deregistered ones) since application start time specified by cmmcaStartTime.")
_CmmcaMpaAggTotalMonitoredPresenceAddressesRegistered_Type = Counter64
_CmmcaMpaAggTotalMonitoredPresenceAddressesRegistered_Object = MibTableColumn
cmmcaMpaAggTotalMonitoredPresenceAddressesRegistered = _CmmcaMpaAggTotalMonitoredPresenceAddressesRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 22),
    _CmmcaMpaAggTotalMonitoredPresenceAddressesRegistered_Type()
)
cmmcaMpaAggTotalMonitoredPresenceAddressesRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalMonitoredPresenceAddressesRegistered.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalMonitoredPresenceAddressesRegistered.setUnits("addresses")
if mibBuilder.loadTexts:
    cmmcaMpaAggTotalMonitoredPresenceAddressesRegistered.setDescription("The total number of Presentities registered with presence server(Including deregistered ones) since application start time specified by cmmcaStartTime.")
_CmmcaMpaRtActiveInteractions_Type = Gauge32
_CmmcaMpaRtActiveInteractions_Object = MibTableColumn
cmmcaMpaRtActiveInteractions = _CmmcaMpaRtActiveInteractions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 23),
    _CmmcaMpaRtActiveInteractions_Type()
)
cmmcaMpaRtActiveInteractions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveInteractions.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveInteractions.setUnits("interactions")
if mibBuilder.loadTexts:
    cmmcaMpaRtActiveInteractions.setDescription("The real time number of Interactions that currently exist.")
_CmmcaMpaRtActivePublishAddresses_Type = Gauge32
_CmmcaMpaRtActivePublishAddresses_Object = MibTableColumn
cmmcaMpaRtActivePublishAddresses = _CmmcaMpaRtActivePublishAddresses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 24),
    _CmmcaMpaRtActivePublishAddresses_Type()
)
cmmcaMpaRtActivePublishAddresses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaRtActivePublishAddresses.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaRtActivePublishAddresses.setUnits("addresses")
if mibBuilder.loadTexts:
    cmmcaMpaRtActivePublishAddresses.setDescription("The real time number of Publishers currently registered with presence server.")
_CmmcaMpaRtTotalPublishAddressesRegistered_Type = Gauge32
_CmmcaMpaRtTotalPublishAddressesRegistered_Object = MibTableColumn
cmmcaMpaRtTotalPublishAddressesRegistered = _CmmcaMpaRtTotalPublishAddressesRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 6, 1, 25),
    _CmmcaMpaRtTotalPublishAddressesRegistered_Type()
)
cmmcaMpaRtTotalPublishAddressesRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaMpaRtTotalPublishAddressesRegistered.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaRtTotalPublishAddressesRegistered.setUnits("addresses")
if mibBuilder.loadTexts:
    cmmcaMpaRtTotalPublishAddressesRegistered.setDescription("The real time number of Publishers registered with presence server(Including deregistered ones).")
_CmmcaRaTable_Object = MibTable
cmmcaRaTable = _CmmcaRaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7)
)
if mibBuilder.loadTexts:
    cmmcaRaTable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaTable.setDescription("This table describes Reporting Adapter (RA) services configured on this Device. Reporting adapters listen to event stream that are produced by runtime components. They then take those events, convert them as appropriate (for example, converting them to a particular version of a schema or applying a security policy of what data can be sent to the reporting database) and then send a new message to the Reporting Subsystem service. This message is sent using durability and persistence to ensure that the message will get to the Reporting Subsystem (RS). Reporting Adapters run on the same Device as the runtime components that they are monitoring. This is because the events that are being produced are delivered on a best-effort basis, and being on the same Device (and in the same JVM) ensures that the adapter will receive the event. This table has a sparse dependent relationship with cmmcaServiceTable and hence uses its index.")
_CmmcaRaEntry_Object = MibTableRow
cmmcaRaEntry = _CmmcaRaEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1)
)
cmmcaRaEntry.setIndexNames(
    (0, "CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceIndex"),
)
if mibBuilder.loadTexts:
    cmmcaRaEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaEntry.setDescription("Each Entry represents a configured RA service. Each entry is indexed by the index in cmmcaServiceTable.")
_CmmcaRaAggMsgReceived_Type = Counter64
_CmmcaRaAggMsgReceived_Object = MibTableColumn
cmmcaRaAggMsgReceived = _CmmcaRaAggMsgReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 1),
    _CmmcaRaAggMsgReceived_Type()
)
cmmcaRaAggMsgReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggMsgReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggMsgReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggMsgReceived.setDescription("The total number of messages received since application start time specified by cmmcaStartTime.")
_CmmcaRaAggMsgSent_Type = Counter64
_CmmcaRaAggMsgSent_Object = MibTableColumn
cmmcaRaAggMsgSent = _CmmcaRaAggMsgSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 2),
    _CmmcaRaAggMsgSent_Type()
)
cmmcaRaAggMsgSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggMsgSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggMsgSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggMsgSent.setDescription("The total number of messages dispatched since application start time specified by cmmcaStartTime.")
_CmmcaRaAggContactDetailMesgReceived_Type = Counter64
_CmmcaRaAggContactDetailMesgReceived_Object = MibTableColumn
cmmcaRaAggContactDetailMesgReceived = _CmmcaRaAggContactDetailMesgReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 3),
    _CmmcaRaAggContactDetailMesgReceived_Type()
)
cmmcaRaAggContactDetailMesgReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggContactDetailMesgReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggContactDetailMesgReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggContactDetailMesgReceived.setDescription("The total number of contact detail messages received since application start time specified by cmmcaStartTime.")
_CmmcaRaAggContactDetailMesgDispatched_Type = Counter64
_CmmcaRaAggContactDetailMesgDispatched_Object = MibTableColumn
cmmcaRaAggContactDetailMesgDispatched = _CmmcaRaAggContactDetailMesgDispatched_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 4),
    _CmmcaRaAggContactDetailMesgDispatched_Type()
)
cmmcaRaAggContactDetailMesgDispatched.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggContactDetailMesgDispatched.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggContactDetailMesgDispatched.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggContactDetailMesgDispatched.setDescription("The total number of contact detail messages dispatched since application start time specified by cmmcaStartTime.")
_CmmcaRaAggContactDetailAttribMsgDispatched_Type = Counter64
_CmmcaRaAggContactDetailAttribMsgDispatched_Object = MibTableColumn
cmmcaRaAggContactDetailAttribMsgDispatched = _CmmcaRaAggContactDetailAttribMsgDispatched_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 5),
    _CmmcaRaAggContactDetailAttribMsgDispatched_Type()
)
cmmcaRaAggContactDetailAttribMsgDispatched.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggContactDetailAttribMsgDispatched.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggContactDetailAttribMsgDispatched.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggContactDetailAttribMsgDispatched.setDescription("The total number of contact detail attributes messages dispatched since application start time specified by cmmcaStartTime.")
_CmmcaRaAggContactSegDetailMsgReceived_Type = Counter64
_CmmcaRaAggContactSegDetailMsgReceived_Object = MibTableColumn
cmmcaRaAggContactSegDetailMsgReceived = _CmmcaRaAggContactSegDetailMsgReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 6),
    _CmmcaRaAggContactSegDetailMsgReceived_Type()
)
cmmcaRaAggContactSegDetailMsgReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggContactSegDetailMsgReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggContactSegDetailMsgReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggContactSegDetailMsgReceived.setDescription("The total number of contact segment detail messages received since application start time specified by cmmcaStartTime.")
_CmmcaRaAggContactSegDetailMesgDispatched_Type = Counter64
_CmmcaRaAggContactSegDetailMesgDispatched_Object = MibTableColumn
cmmcaRaAggContactSegDetailMesgDispatched = _CmmcaRaAggContactSegDetailMesgDispatched_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 7),
    _CmmcaRaAggContactSegDetailMesgDispatched_Type()
)
cmmcaRaAggContactSegDetailMesgDispatched.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggContactSegDetailMesgDispatched.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggContactSegDetailMesgDispatched.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggContactSegDetailMesgDispatched.setDescription("The total number of contact segment detail messages dispatched since application start time specified by cmmcaStartTime.")
_CmmcaRaAggContactSegMediaDetailMsgDispatched_Type = Counter64
_CmmcaRaAggContactSegMediaDetailMsgDispatched_Object = MibTableColumn
cmmcaRaAggContactSegMediaDetailMsgDispatched = _CmmcaRaAggContactSegMediaDetailMsgDispatched_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 8),
    _CmmcaRaAggContactSegMediaDetailMsgDispatched_Type()
)
cmmcaRaAggContactSegMediaDetailMsgDispatched.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggContactSegMediaDetailMsgDispatched.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggContactSegMediaDetailMsgDispatched.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggContactSegMediaDetailMsgDispatched.setDescription("The total number of contact segment media detail messages dispatched since application start time specified by cmmcaStartTime.")
_CmmcaRaAggResourceTaskDetailMsgReceived_Type = Counter64
_CmmcaRaAggResourceTaskDetailMsgReceived_Object = MibTableColumn
cmmcaRaAggResourceTaskDetailMsgReceived = _CmmcaRaAggResourceTaskDetailMsgReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 9),
    _CmmcaRaAggResourceTaskDetailMsgReceived_Type()
)
cmmcaRaAggResourceTaskDetailMsgReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggResourceTaskDetailMsgReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggResourceTaskDetailMsgReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggResourceTaskDetailMsgReceived.setDescription("The total number of resource task detail messages received since application start time specified by cmmcaStartTime.")
_CmmcaRaAggResourceTaskDetailMsgDispatched_Type = Counter64
_CmmcaRaAggResourceTaskDetailMsgDispatched_Object = MibTableColumn
cmmcaRaAggResourceTaskDetailMsgDispatched = _CmmcaRaAggResourceTaskDetailMsgDispatched_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 10),
    _CmmcaRaAggResourceTaskDetailMsgDispatched_Type()
)
cmmcaRaAggResourceTaskDetailMsgDispatched.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggResourceTaskDetailMsgDispatched.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggResourceTaskDetailMsgDispatched.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggResourceTaskDetailMsgDispatched.setDescription("The total number of resource task detail messages dispatched since application start time specified by cmmcaStartTime.")
_CmmcaRaAggTaskStateChangeMsgReceived_Type = Counter64
_CmmcaRaAggTaskStateChangeMsgReceived_Object = MibTableColumn
cmmcaRaAggTaskStateChangeMsgReceived = _CmmcaRaAggTaskStateChangeMsgReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 11),
    _CmmcaRaAggTaskStateChangeMsgReceived_Type()
)
cmmcaRaAggTaskStateChangeMsgReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggTaskStateChangeMsgReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggTaskStateChangeMsgReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggTaskStateChangeMsgReceived.setDescription("The total number of task state change messages received since application start time specified by cmmcaStartTime.")
_CmmcaRaAggResourceStateChngMesgReceived_Type = Counter64
_CmmcaRaAggResourceStateChngMesgReceived_Object = MibTableColumn
cmmcaRaAggResourceStateChngMesgReceived = _CmmcaRaAggResourceStateChngMesgReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 12),
    _CmmcaRaAggResourceStateChngMesgReceived_Type()
)
cmmcaRaAggResourceStateChngMesgReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggResourceStateChngMesgReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggResourceStateChngMesgReceived.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggResourceStateChngMesgReceived.setDescription("The total number of resource state change messages received since application start time specified by cmmcaStartTime.")
_CmmcaRaAggResourceStateChngMsgDispatched_Type = Counter64
_CmmcaRaAggResourceStateChngMsgDispatched_Object = MibTableColumn
cmmcaRaAggResourceStateChngMsgDispatched = _CmmcaRaAggResourceStateChngMsgDispatched_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 13),
    _CmmcaRaAggResourceStateChngMsgDispatched_Type()
)
cmmcaRaAggResourceStateChngMsgDispatched.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggResourceStateChngMsgDispatched.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggResourceStateChngMsgDispatched.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggResourceStateChngMsgDispatched.setDescription("The total number of resource state change messages dispatched since application start time specified by cmmcaStartTime.")
_CmmcaRaAggVersionResponseRecieved_Type = Counter64
_CmmcaRaAggVersionResponseRecieved_Object = MibTableColumn
cmmcaRaAggVersionResponseRecieved = _CmmcaRaAggVersionResponseRecieved_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 14),
    _CmmcaRaAggVersionResponseRecieved_Type()
)
cmmcaRaAggVersionResponseRecieved.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggVersionResponseRecieved.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggVersionResponseRecieved.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggVersionResponseRecieved.setDescription("The total number of version response messages received since application start time specified by cmmcaStartTime.")
_CmmcaRaAggVersionRequestDispatched_Type = Counter64
_CmmcaRaAggVersionRequestDispatched_Object = MibTableColumn
cmmcaRaAggVersionRequestDispatched = _CmmcaRaAggVersionRequestDispatched_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 15),
    _CmmcaRaAggVersionRequestDispatched_Type()
)
cmmcaRaAggVersionRequestDispatched.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggVersionRequestDispatched.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggVersionRequestDispatched.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggVersionRequestDispatched.setDescription("The total number of version request messages dispatched since application start time specified by cmmcaStartTime.")
_CmmcaRaAggNodeSyncDispatched_Type = Counter64
_CmmcaRaAggNodeSyncDispatched_Object = MibTableColumn
cmmcaRaAggNodeSyncDispatched = _CmmcaRaAggNodeSyncDispatched_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 7, 1, 16),
    _CmmcaRaAggNodeSyncDispatched_Type()
)
cmmcaRaAggNodeSyncDispatched.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRaAggNodeSyncDispatched.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaAggNodeSyncDispatched.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaRaAggNodeSyncDispatched.setDescription("The total number of node synchronization messages dispatched since application start time specified by cmmcaStartTime.")
_CmmcaRsTable_Object = MibTable
cmmcaRsTable = _CmmcaRsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8)
)
if mibBuilder.loadTexts:
    cmmcaRsTable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsTable.setDescription("This table describes Reporting Subsystem(RS) services configured on this Device. Reporting Subsystem (RS) receives reporting messages from Reporting Adapter(s) (RA(s)) and writes historical data into the database. Configuration data will be replicated from run-time Devices to Reporting Database. End users are provided with a set of report templates to generate historical reports which consist of both historical data and configuration data. This table has a sparse dependent relationship with cmmcaServiceTable and hence uses its index.")
_CmmcaRsEntry_Object = MibTableRow
cmmcaRsEntry = _CmmcaRsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1)
)
cmmcaRsEntry.setIndexNames(
    (0, "CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceIndex"),
)
if mibBuilder.loadTexts:
    cmmcaRsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsEntry.setDescription("Each Entry represents a configured RS service. Each entry is indexed by the index of cmmcaServiceTable.")
_CmmcaRsAggTotalContactDetailRecords_Type = Counter64
_CmmcaRsAggTotalContactDetailRecords_Object = MibTableColumn
cmmcaRsAggTotalContactDetailRecords = _CmmcaRsAggTotalContactDetailRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 1),
    _CmmcaRsAggTotalContactDetailRecords_Type()
)
cmmcaRsAggTotalContactDetailRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalContactDetailRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalContactDetailRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalContactDetailRecords.setDescription("Total number of Contact Detail Records written to the database since since application start time specified by cmmcaStartTime. For each ContactDetail Record written this metric will be incremented by one.")
_CmmcaRsAggTotalContactDetailAttributeRecords_Type = Counter64
_CmmcaRsAggTotalContactDetailAttributeRecords_Object = MibTableColumn
cmmcaRsAggTotalContactDetailAttributeRecords = _CmmcaRsAggTotalContactDetailAttributeRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 2),
    _CmmcaRsAggTotalContactDetailAttributeRecords_Type()
)
cmmcaRsAggTotalContactDetailAttributeRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalContactDetailAttributeRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalContactDetailAttributeRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalContactDetailAttributeRecords.setDescription("Total number of ContactDetailAttribute Records written to the database since application start time specified by cmmcaStartTime. For each ContactDetailAttribute record written this metric will be incremented by one.")
_CmmcaRsAggTotalContactSegmentDetailRecords_Type = Counter64
_CmmcaRsAggTotalContactSegmentDetailRecords_Object = MibTableColumn
cmmcaRsAggTotalContactSegmentDetailRecords = _CmmcaRsAggTotalContactSegmentDetailRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 3),
    _CmmcaRsAggTotalContactSegmentDetailRecords_Type()
)
cmmcaRsAggTotalContactSegmentDetailRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalContactSegmentDetailRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalContactSegmentDetailRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalContactSegmentDetailRecords.setDescription("Total number of Contact Segment Detail Records written to the database since application start time specified by cmmcaStartTime. For each ContactSegmentDetail Record written this metric will be incremented by one.")
_CmmcaRsAggTotalResourceTaskDetailRecords_Type = Counter64
_CmmcaRsAggTotalResourceTaskDetailRecords_Object = MibTableColumn
cmmcaRsAggTotalResourceTaskDetailRecords = _CmmcaRsAggTotalResourceTaskDetailRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 4),
    _CmmcaRsAggTotalResourceTaskDetailRecords_Type()
)
cmmcaRsAggTotalResourceTaskDetailRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalResourceTaskDetailRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalResourceTaskDetailRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalResourceTaskDetailRecords.setDescription("Total number of ResourceTaskDetail Records written to the database since application start time specified by cmmcaStartTime. For each ResourceTaskDetail Record written this metric will be incremented by one.")
_CmmcaRsAggTotalResourceEventDetailRecords_Type = Counter64
_CmmcaRsAggTotalResourceEventDetailRecords_Object = MibTableColumn
cmmcaRsAggTotalResourceEventDetailRecords = _CmmcaRsAggTotalResourceEventDetailRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 5),
    _CmmcaRsAggTotalResourceEventDetailRecords_Type()
)
cmmcaRsAggTotalResourceEventDetailRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalResourceEventDetailRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalResourceEventDetailRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalResourceEventDetailRecords.setDescription("Total number of ResourceEventDetail Records written to the database since application start time specified by cmmcaStartTime. For each ResourceEventDetail Record written this metric will be incremented by one.")
_CmmcaRsAggTotalAssignmentQueDetailRecords_Type = Counter64
_CmmcaRsAggTotalAssignmentQueDetailRecords_Object = MibTableColumn
cmmcaRsAggTotalAssignmentQueDetailRecords = _CmmcaRsAggTotalAssignmentQueDetailRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 6),
    _CmmcaRsAggTotalAssignmentQueDetailRecords_Type()
)
cmmcaRsAggTotalAssignmentQueDetailRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalAssignmentQueDetailRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalAssignmentQueDetailRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalAssignmentQueDetailRecords.setDescription("Total number of AssignmentQueueDetail Records written to the database since application start time specified by cmmcaStartTime. For each AssignmentQueueDetail Record written this metric will be incremented by one.")
_CmmcaRsAggTotalAssignmentQueAttribRecords_Type = Counter64
_CmmcaRsAggTotalAssignmentQueAttribRecords_Object = MibTableColumn
cmmcaRsAggTotalAssignmentQueAttribRecords = _CmmcaRsAggTotalAssignmentQueAttribRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 7),
    _CmmcaRsAggTotalAssignmentQueAttribRecords_Type()
)
cmmcaRsAggTotalAssignmentQueAttribRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalAssignmentQueAttribRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalAssignmentQueAttribRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalAssignmentQueAttribRecords.setDescription("Total number of AssignmentQueueAttribute Records written to the database since application start time specified by cmmcaStartTime. For each AssignmentQueueAttribute written received, this metric will be incremented by one.")
_CmmcaRsAggTotalContactSegmentMediaDetailRecords_Type = Counter64
_CmmcaRsAggTotalContactSegmentMediaDetailRecords_Object = MibTableColumn
cmmcaRsAggTotalContactSegmentMediaDetailRecords = _CmmcaRsAggTotalContactSegmentMediaDetailRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 8),
    _CmmcaRsAggTotalContactSegmentMediaDetailRecords_Type()
)
cmmcaRsAggTotalContactSegmentMediaDetailRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalContactSegmentMediaDetailRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalContactSegmentMediaDetailRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalContactSegmentMediaDetailRecords.setDescription("Total number of Contact Segment Media Detail Records written to the database since application start time specified by cmmcaStartTime. For each ContactSegment media Detail Record written this metric will be incremented by one.")
_CmmcaRsAggTotalDBWrites_Type = Counter64
_CmmcaRsAggTotalDBWrites_Object = MibTableColumn
cmmcaRsAggTotalDBWrites = _CmmcaRsAggTotalDBWrites_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 9),
    _CmmcaRsAggTotalDBWrites_Type()
)
cmmcaRsAggTotalDBWrites.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalDBWrites.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalDBWrites.setUnits("writes")
if mibBuilder.loadTexts:
    cmmcaRsAggTotalDBWrites.setDescription("Total number of writes to the database by the Reporting Server since application start time specified by cmmcaStartTime. For each write to the database by the Reporting Server, this metric will be increased by one.")
_CmmcaRsIntContactDetailRecords_Type = Gauge32
_CmmcaRsIntContactDetailRecords_Object = MibTableColumn
cmmcaRsIntContactDetailRecords = _CmmcaRsIntContactDetailRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 10),
    _CmmcaRsIntContactDetailRecords_Type()
)
cmmcaRsIntContactDetailRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsIntContactDetailRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsIntContactDetailRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsIntContactDetailRecords.setDescription("Total number of ContactDetailRecords written to the database by the Reporting Server during the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRsIntContactDetailAttribRecords_Type = Gauge32
_CmmcaRsIntContactDetailAttribRecords_Object = MibTableColumn
cmmcaRsIntContactDetailAttribRecords = _CmmcaRsIntContactDetailAttribRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 11),
    _CmmcaRsIntContactDetailAttribRecords_Type()
)
cmmcaRsIntContactDetailAttribRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsIntContactDetailAttribRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsIntContactDetailAttribRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsIntContactDetailAttribRecords.setDescription("Total number of ContactDetailAttribute Records written to the database by the Reporting Server during the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRsIntContactSegmentDetailRecords_Type = Gauge32
_CmmcaRsIntContactSegmentDetailRecords_Object = MibTableColumn
cmmcaRsIntContactSegmentDetailRecords = _CmmcaRsIntContactSegmentDetailRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 12),
    _CmmcaRsIntContactSegmentDetailRecords_Type()
)
cmmcaRsIntContactSegmentDetailRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsIntContactSegmentDetailRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsIntContactSegmentDetailRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsIntContactSegmentDetailRecords.setDescription("Total number of ContactSegmentDetail Records written to the database by the Reporting Server during the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRsIntResourceTaskDetailRecords_Type = Gauge32
_CmmcaRsIntResourceTaskDetailRecords_Object = MibTableColumn
cmmcaRsIntResourceTaskDetailRecords = _CmmcaRsIntResourceTaskDetailRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 13),
    _CmmcaRsIntResourceTaskDetailRecords_Type()
)
cmmcaRsIntResourceTaskDetailRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsIntResourceTaskDetailRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsIntResourceTaskDetailRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsIntResourceTaskDetailRecords.setDescription("Total number of ResourceTaskDetail Records written to the database by the Reporting Server during the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRsIntResourceEventDetailRecords_Type = Gauge32
_CmmcaRsIntResourceEventDetailRecords_Object = MibTableColumn
cmmcaRsIntResourceEventDetailRecords = _CmmcaRsIntResourceEventDetailRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 14),
    _CmmcaRsIntResourceEventDetailRecords_Type()
)
cmmcaRsIntResourceEventDetailRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsIntResourceEventDetailRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsIntResourceEventDetailRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsIntResourceEventDetailRecords.setDescription("Total number of ResourceEventDetail Records written to the database by the Reporting Server during the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRsIntAssignmentQueDetailRecords_Type = Gauge32
_CmmcaRsIntAssignmentQueDetailRecords_Object = MibTableColumn
cmmcaRsIntAssignmentQueDetailRecords = _CmmcaRsIntAssignmentQueDetailRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 15),
    _CmmcaRsIntAssignmentQueDetailRecords_Type()
)
cmmcaRsIntAssignmentQueDetailRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsIntAssignmentQueDetailRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsIntAssignmentQueDetailRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsIntAssignmentQueDetailRecords.setDescription("Total number of AssignmentQueueDetail Records written to the database by the Reporting Server during the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRsIntAssignmentQueAttribRecords_Type = Gauge32
_CmmcaRsIntAssignmentQueAttribRecords_Object = MibTableColumn
cmmcaRsIntAssignmentQueAttribRecords = _CmmcaRsIntAssignmentQueAttribRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 16),
    _CmmcaRsIntAssignmentQueAttribRecords_Type()
)
cmmcaRsIntAssignmentQueAttribRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsIntAssignmentQueAttribRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsIntAssignmentQueAttribRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsIntAssignmentQueAttribRecords.setDescription("Total number of AddignmentQueueAttribute Records written to the database by the Reporting Server during the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRsIntContactSegmentMediaDetailRecords_Type = Gauge32
_CmmcaRsIntContactSegmentMediaDetailRecords_Object = MibTableColumn
cmmcaRsIntContactSegmentMediaDetailRecords = _CmmcaRsIntContactSegmentMediaDetailRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 17),
    _CmmcaRsIntContactSegmentMediaDetailRecords_Type()
)
cmmcaRsIntContactSegmentMediaDetailRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsIntContactSegmentMediaDetailRecords.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsIntContactSegmentMediaDetailRecords.setUnits("records")
if mibBuilder.loadTexts:
    cmmcaRsIntContactSegmentMediaDetailRecords.setDescription("Total number of Contact Segment Media Detail Records written to the database by the Reporting Server during the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRsIntDBWrites_Type = Gauge32
_CmmcaRsIntDBWrites_Object = MibTableColumn
cmmcaRsIntDBWrites = _CmmcaRsIntDBWrites_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 18),
    _CmmcaRsIntDBWrites_Type()
)
cmmcaRsIntDBWrites.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsIntDBWrites.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsIntDBWrites.setUnits("writes")
if mibBuilder.loadTexts:
    cmmcaRsIntDBWrites.setDescription("IntervalDBWrites is an interval metric indicating the total number of writes to the database made by the Reporting Server during the last interval specified by the corresponding cmmcaServiceIntPeriod in cmmcaServiceTable.")
_CmmcaRsRtDBStatus_Type = SnmpAdminString
_CmmcaRsRtDBStatus_Object = MibTableColumn
cmmcaRsRtDBStatus = _CmmcaRsRtDBStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 19),
    _CmmcaRsRtDBStatus_Type()
)
cmmcaRsRtDBStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsRtDBStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsRtDBStatus.setDescription("A descriptive text used to indicate the current status associated with the Reporting database Server.")
_CmmcaRsRtNumberActiveDBUserSessions_Type = Gauge32
_CmmcaRsRtNumberActiveDBUserSessions_Object = MibTableColumn
cmmcaRsRtNumberActiveDBUserSessions = _CmmcaRsRtNumberActiveDBUserSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 20),
    _CmmcaRsRtNumberActiveDBUserSessions_Type()
)
cmmcaRsRtNumberActiveDBUserSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsRtNumberActiveDBUserSessions.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsRtNumberActiveDBUserSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    cmmcaRsRtNumberActiveDBUserSessions.setDescription("Current number of active Reporting database User sessions.")
_CmmcaRsDBSizeAllocated_Type = CounterBasedGauge64
_CmmcaRsDBSizeAllocated_Object = MibTableColumn
cmmcaRsDBSizeAllocated = _CmmcaRsDBSizeAllocated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 21),
    _CmmcaRsDBSizeAllocated_Type()
)
cmmcaRsDBSizeAllocated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsDBSizeAllocated.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsDBSizeAllocated.setUnits("bytes")
if mibBuilder.loadTexts:
    cmmcaRsDBSizeAllocated.setDescription("The real time allocated size (bytes) of the Reporting Server database.")
_CmmcaRsRtDBSpaceUsed_Type = CounterBasedGauge64
_CmmcaRsRtDBSpaceUsed_Object = MibTableColumn
cmmcaRsRtDBSpaceUsed = _CmmcaRsRtDBSpaceUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 22),
    _CmmcaRsRtDBSpaceUsed_Type()
)
cmmcaRsRtDBSpaceUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsRtDBSpaceUsed.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsRtDBSpaceUsed.setUnits("bytes")
if mibBuilder.loadTexts:
    cmmcaRsRtDBSpaceUsed.setDescription("The real time number of bytes of used database space.")
_CmmcaRsRtDBSpaceFree_Type = CounterBasedGauge64
_CmmcaRsRtDBSpaceFree_Object = MibTableColumn
cmmcaRsRtDBSpaceFree = _CmmcaRsRtDBSpaceFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 23),
    _CmmcaRsRtDBSpaceFree_Type()
)
cmmcaRsRtDBSpaceFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsRtDBSpaceFree.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsRtDBSpaceFree.setUnits("bytes")
if mibBuilder.loadTexts:
    cmmcaRsRtDBSpaceFree.setDescription("The real time number of bytes of free database space.")
_CmmcaRsRtDBPercentUsed_Type = Gauge32
_CmmcaRsRtDBPercentUsed_Object = MibTableColumn
cmmcaRsRtDBPercentUsed = _CmmcaRsRtDBPercentUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 24),
    _CmmcaRsRtDBPercentUsed_Type()
)
cmmcaRsRtDBPercentUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsRtDBPercentUsed.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsRtDBPercentUsed.setUnits("percentage")
if mibBuilder.loadTexts:
    cmmcaRsRtDBPercentUsed.setDescription("The real time percentage of used database space.")
_CmmcaRsRtDBPercentFree_Type = Gauge32
_CmmcaRsRtDBPercentFree_Object = MibTableColumn
cmmcaRsRtDBPercentFree = _CmmcaRsRtDBPercentFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 25),
    _CmmcaRsRtDBPercentFree_Type()
)
cmmcaRsRtDBPercentFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsRtDBPercentFree.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsRtDBPercentFree.setUnits("percentage")
if mibBuilder.loadTexts:
    cmmcaRsRtDBPercentFree.setDescription("The real time percentage of free database space.")
_CmmcaRsRtTransactionLogSize_Type = CounterBasedGauge64
_CmmcaRsRtTransactionLogSize_Object = MibTableColumn
cmmcaRsRtTransactionLogSize = _CmmcaRsRtTransactionLogSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 8, 1, 26),
    _CmmcaRsRtTransactionLogSize_Type()
)
cmmcaRsRtTransactionLogSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaRsRtTransactionLogSize.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsRtTransactionLogSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cmmcaRsRtTransactionLogSize.setDescription("The real time size of the transaction log in Reporting Server database.")
_CmmcaIcmgwTable_Object = MibTable
cmmcaIcmgwTable = _CmmcaIcmgwTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9)
)
if mibBuilder.loadTexts:
    cmmcaIcmgwTable.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwTable.setDescription("This table describes ICM Gateway(ICMGW) services configured on this Device. The ICM Gateway talks to the ERS PG of ICM over the GED-188 (ACMI) protocol. It sends agent state information to the ICM so that the ICM knows whether or not to route calls to Cisco Unified Expert Advisor and if so to which skill groups, i.e. assignment queues. Another critical function is to allow translation routing of calls from ICM and getting call context information from those calls into CUEA. Unlike a conventional ACD, the ICM Gateway doesnt track individual calls and generate every call event to the PIM. Instead, it relays agent status events to the ERS PG, and the PG is then able to fabricate real-time agent/skill-group reports and sends to the ICM Central Controller. The ICM Gateway also forwards call termination details to the PG and based on those the modified OPC at the PG can create half-hour reports. This table has a sparse dependent relationship with cmmcaServiceTable and hence uses its index.")
_CmmcaIcmgwEntry_Object = MibTableRow
cmmcaIcmgwEntry = _CmmcaIcmgwEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1)
)
cmmcaIcmgwEntry.setIndexNames(
    (0, "CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceIndex"),
)
if mibBuilder.loadTexts:
    cmmcaIcmgwEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwEntry.setDescription("Each Entry represents a configured ICMGateway (ICMGW). Each entry is indexed by the index of cmmcaServiceTable.")
_CmmcaIcmgwAggSocketConnects_Type = Counter64
_CmmcaIcmgwAggSocketConnects_Object = MibTableColumn
cmmcaIcmgwAggSocketConnects = _CmmcaIcmgwAggSocketConnects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 1),
    _CmmcaIcmgwAggSocketConnects_Type()
)
cmmcaIcmgwAggSocketConnects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggSocketConnects.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggSocketConnects.setUnits("sockets")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggSocketConnects.setDescription("The total number of socket connections since application start time specified by cmmcaStartTime.")
_CmmcaIcmgwAggSocketDisconnects_Type = Counter64
_CmmcaIcmgwAggSocketDisconnects_Object = MibTableColumn
cmmcaIcmgwAggSocketDisconnects = _CmmcaIcmgwAggSocketDisconnects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 2),
    _CmmcaIcmgwAggSocketDisconnects_Type()
)
cmmcaIcmgwAggSocketDisconnects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggSocketDisconnects.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggSocketDisconnects.setUnits("sockets")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggSocketDisconnects.setDescription("The total number of socket disconnections since application start time specified by cmmcaStartTime.")
_CmmcaIcmgwAggACMIBytesSent_Type = Counter64
_CmmcaIcmgwAggACMIBytesSent_Object = MibTableColumn
cmmcaIcmgwAggACMIBytesSent = _CmmcaIcmgwAggACMIBytesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 3),
    _CmmcaIcmgwAggACMIBytesSent_Type()
)
cmmcaIcmgwAggACMIBytesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggACMIBytesSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggACMIBytesSent.setUnits("bytes")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggACMIBytesSent.setDescription("The total number of bytes sent to the PIM since application start time specified by cmmcaStartTime.")
_CmmcaIcmgwAggACMIBytesRcvd_Type = Counter64
_CmmcaIcmgwAggACMIBytesRcvd_Object = MibTableColumn
cmmcaIcmgwAggACMIBytesRcvd = _CmmcaIcmgwAggACMIBytesRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 4),
    _CmmcaIcmgwAggACMIBytesRcvd_Type()
)
cmmcaIcmgwAggACMIBytesRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggACMIBytesRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggACMIBytesRcvd.setUnits("bytes")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggACMIBytesRcvd.setDescription("The total number of bytes received from the PIM since application start time specified by cmmcaStartTime.")
_CmmcaIcmgwAggACMIMsgsSent_Type = Counter64
_CmmcaIcmgwAggACMIMsgsSent_Object = MibTableColumn
cmmcaIcmgwAggACMIMsgsSent = _CmmcaIcmgwAggACMIMsgsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 5),
    _CmmcaIcmgwAggACMIMsgsSent_Type()
)
cmmcaIcmgwAggACMIMsgsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggACMIMsgsSent.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggACMIMsgsSent.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggACMIMsgsSent.setDescription("The total number of messages sent to the PIM since application start time specified by cmmcaStartTime.")
_CmmcaIcmgwAggACMIMsgsRcvd_Type = Counter64
_CmmcaIcmgwAggACMIMsgsRcvd_Object = MibTableColumn
cmmcaIcmgwAggACMIMsgsRcvd = _CmmcaIcmgwAggACMIMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 6),
    _CmmcaIcmgwAggACMIMsgsRcvd_Type()
)
cmmcaIcmgwAggACMIMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggACMIMsgsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggACMIMsgsRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggACMIMsgsRcvd.setDescription("The total number of messages received from the PIM since application start time specified by cmmcaStartTime.")
_CmmcaIcmgwRtACMIOutQueueDepth_Type = Gauge32
_CmmcaIcmgwRtACMIOutQueueDepth_Object = MibTableColumn
cmmcaIcmgwRtACMIOutQueueDepth = _CmmcaIcmgwRtACMIOutQueueDepth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 7),
    _CmmcaIcmgwRtACMIOutQueueDepth_Type()
)
cmmcaIcmgwRtACMIOutQueueDepth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtACMIOutQueueDepth.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtACMIOutQueueDepth.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtACMIOutQueueDepth.setDescription("The current ACMI output queue depth.")
_CmmcaIcmgwRtACMIOutQueueWait_Type = Gauge32
_CmmcaIcmgwRtACMIOutQueueWait_Object = MibTableColumn
cmmcaIcmgwRtACMIOutQueueWait = _CmmcaIcmgwRtACMIOutQueueWait_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 8),
    _CmmcaIcmgwRtACMIOutQueueWait_Type()
)
cmmcaIcmgwRtACMIOutQueueWait.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtACMIOutQueueWait.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtACMIOutQueueWait.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtACMIOutQueueWait.setDescription("The real time Queuing time of the message in the ACMI output queue in milliseconds.")
_CmmcaIcmgwRtAgentsMonitored_Type = Gauge32
_CmmcaIcmgwRtAgentsMonitored_Object = MibTableColumn
cmmcaIcmgwRtAgentsMonitored = _CmmcaIcmgwRtAgentsMonitored_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 9),
    _CmmcaIcmgwRtAgentsMonitored_Type()
)
cmmcaIcmgwRtAgentsMonitored.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtAgentsMonitored.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtAgentsMonitored.setUnits("agents")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtAgentsMonitored.setDescription("The real time number of agents being monitored.")
_CmmcaIcmgwRtAqsMonitored_Type = Gauge32
_CmmcaIcmgwRtAqsMonitored_Object = MibTableColumn
cmmcaIcmgwRtAqsMonitored = _CmmcaIcmgwRtAqsMonitored_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 10),
    _CmmcaIcmgwRtAqsMonitored_Type()
)
cmmcaIcmgwRtAqsMonitored.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtAqsMonitored.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtAqsMonitored.setUnits("queues")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtAqsMonitored.setDescription("The real time number of Assignment Queues being monitored.")
_CmmcaIcmgwRtRoutesMonitored_Type = Gauge32
_CmmcaIcmgwRtRoutesMonitored_Object = MibTableColumn
cmmcaIcmgwRtRoutesMonitored = _CmmcaIcmgwRtRoutesMonitored_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 11),
    _CmmcaIcmgwRtRoutesMonitored_Type()
)
cmmcaIcmgwRtRoutesMonitored.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtRoutesMonitored.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtRoutesMonitored.setUnits("routes")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtRoutesMonitored.setDescription("The real time number of DNIS being monitored.")
_CmmcaIcmgwRtPendingQueryAgentStateDlgs_Type = Gauge32
_CmmcaIcmgwRtPendingQueryAgentStateDlgs_Object = MibTableColumn
cmmcaIcmgwRtPendingQueryAgentStateDlgs = _CmmcaIcmgwRtPendingQueryAgentStateDlgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 12),
    _CmmcaIcmgwRtPendingQueryAgentStateDlgs_Type()
)
cmmcaIcmgwRtPendingQueryAgentStateDlgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtPendingQueryAgentStateDlgs.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtPendingQueryAgentStateDlgs.setUnits("dialogues")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtPendingQueryAgentStateDlgs.setDescription("The real time number of pending QueryAgentState dialogues.")
_CmmcaIcmgwRtPendingGetContactDetailDlgs_Type = Gauge32
_CmmcaIcmgwRtPendingGetContactDetailDlgs_Object = MibTableColumn
cmmcaIcmgwRtPendingGetContactDetailDlgs = _CmmcaIcmgwRtPendingGetContactDetailDlgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 13),
    _CmmcaIcmgwRtPendingGetContactDetailDlgs_Type()
)
cmmcaIcmgwRtPendingGetContactDetailDlgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtPendingGetContactDetailDlgs.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtPendingGetContactDetailDlgs.setUnits("dialogues")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtPendingGetContactDetailDlgs.setDescription("The real time number of pending GetContactDetail dialogues.")
_CmmcaIcmgwAggQueryAgentStateTimeouts_Type = Counter64
_CmmcaIcmgwAggQueryAgentStateTimeouts_Object = MibTableColumn
cmmcaIcmgwAggQueryAgentStateTimeouts = _CmmcaIcmgwAggQueryAgentStateTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 14),
    _CmmcaIcmgwAggQueryAgentStateTimeouts_Type()
)
cmmcaIcmgwAggQueryAgentStateTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggQueryAgentStateTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggQueryAgentStateTimeouts.setUnits("timeouts")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggQueryAgentStateTimeouts.setDescription("The total number of QueryAgentState timeouts since application start time specified by cmmcaStartTime.")
_CmmcaIcmgwAggGetContactDetailTimeouts_Type = Counter64
_CmmcaIcmgwAggGetContactDetailTimeouts_Object = MibTableColumn
cmmcaIcmgwAggGetContactDetailTimeouts = _CmmcaIcmgwAggGetContactDetailTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 15),
    _CmmcaIcmgwAggGetContactDetailTimeouts_Type()
)
cmmcaIcmgwAggGetContactDetailTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggGetContactDetailTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggGetContactDetailTimeouts.setUnits("timeouts")
if mibBuilder.loadTexts:
    cmmcaIcmgwAggGetContactDetailTimeouts.setDescription("The total Number of GetContactDetail timeouts since application start time specified by cmmcaStartTime.")
_CmmcaIcmgwRtQueryAgentStateDelay_Type = Gauge32
_CmmcaIcmgwRtQueryAgentStateDelay_Object = MibTableColumn
cmmcaIcmgwRtQueryAgentStateDelay = _CmmcaIcmgwRtQueryAgentStateDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 16),
    _CmmcaIcmgwRtQueryAgentStateDelay_Type()
)
cmmcaIcmgwRtQueryAgentStateDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtQueryAgentStateDelay.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtQueryAgentStateDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtQueryAgentStateDelay.setDescription("The real time QueryAgentState response delay.")
_CmmcaIcmgwRtGetContactDetailDelay_Type = Gauge32
_CmmcaIcmgwRtGetContactDetailDelay_Object = MibTableColumn
cmmcaIcmgwRtGetContactDetailDelay = _CmmcaIcmgwRtGetContactDetailDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 17),
    _CmmcaIcmgwRtGetContactDetailDelay_Type()
)
cmmcaIcmgwRtGetContactDetailDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtGetContactDetailDelay.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtGetContactDetailDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtGetContactDetailDelay.setDescription("The real time GetContactDetail response delay.")
_CmmcaIcmgwRtPendingCallTermEvents_Type = Gauge32
_CmmcaIcmgwRtPendingCallTermEvents_Object = MibTableColumn
cmmcaIcmgwRtPendingCallTermEvents = _CmmcaIcmgwRtPendingCallTermEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 6, 9, 1, 18),
    _CmmcaIcmgwRtPendingCallTermEvents_Type()
)
cmmcaIcmgwRtPendingCallTermEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtPendingCallTermEvents.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtPendingCallTermEvents.setUnits("messages")
if mibBuilder.loadTexts:
    cmmcaIcmgwRtPendingCallTermEvents.setDescription("The real time number of pending CallTerminationEvent messages.")
_CmmcaNotificationInfo_ObjectIdentity = ObjectIdentity
cmmcaNotificationInfo = _CmmcaNotificationInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 7)
)
_CmmcaEventMessageId_Type = Unsigned32
_CmmcaEventMessageId_Object = MibScalar
cmmcaEventMessageId = _CmmcaEventMessageId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 7, 1),
    _CmmcaEventMessageId_Type()
)
cmmcaEventMessageId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmmcaEventMessageId.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEventMessageId.setDescription("The event message ID is the unique notification message identifier that was assigned by the CUEA application. This identifier is unique for each different notification but consistent for each instance of the same notification.")
_CmmcaEventHostName_Type = SnmpAdminString
_CmmcaEventHostName_Object = MibScalar
cmmcaEventHostName = _CmmcaEventHostName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 7, 2),
    _CmmcaEventHostName_Type()
)
cmmcaEventHostName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmmcaEventHostName.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEventHostName.setDescription("The event host name object specifies the host name or the fully qualified domain name of the CUEA server from which this event originated.")
_CmmcaEventAppName_Type = SnmpAdminString
_CmmcaEventAppName_Object = MibScalar
cmmcaEventAppName = _CmmcaEventAppName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 7, 3),
    _CmmcaEventAppName_Type()
)
cmmcaEventAppName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmmcaEventAppName.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEventAppName.setDescription("The event application name object specifies the service-specific name of the functional service that generated this notification. This name will vary, both in content and in format, based on the service that generated the notification. For example, the name for the first CM service may be CUEA_CM1 while the third MPA service name may be CUEA_MPA3. By convention, the application version number shall appear in the application name as well, thus the second CM service application name for Cisco Unified Expert Advisor version 1.0 will be CUEA_1_0_CM2.")
_CmmcaEventMessageName_Type = SnmpAdminString
_CmmcaEventMessageName_Object = MibScalar
cmmcaEventMessageName = _CmmcaEventMessageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 7, 4),
    _CmmcaEventMessageName_Type()
)
cmmcaEventMessageName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmmcaEventMessageName.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEventMessageName.setDescription("The event message name object specifies the service-specific name of the Expert Advisor service notification message. This name will vary, both in content and in format, based on the event itself. The object value is used to group and correlate similar notifications.")


class _CmmcaEventState_Type(Integer32):
    """Custom type cmmcaEventState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("raise", 1),
          ("clear", 2))
    )


_CmmcaEventState_Type.__name__ = "Integer32"
_CmmcaEventState_Object = MibScalar
cmmcaEventState = _CmmcaEventState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 7, 5),
    _CmmcaEventState_Type()
)
cmmcaEventState.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmmcaEventState.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEventState.setDescription("The event state object identifies the state (not to be confused with severity) of the notification and potentially the current state of the functional component that generated the notification. The possible states are: 'raise': A raise state identifies a notification received as a result of a health-impacting condition, such as a process failure. A subsequent clear state notification will follow when the error condition is resolved. 'clear': The clear state indicates that the condition which generated a previous raise notification has been resolved.")
_CmmcaEventSeverity_Type = CmmcaSeverityLevel
_CmmcaEventSeverity_Object = MibScalar
cmmcaEventSeverity = _CmmcaEventSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 7, 6),
    _CmmcaEventSeverity_Type()
)
cmmcaEventSeverity.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmmcaEventSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEventSeverity.setDescription("The event severity object indicates the severity level of this notification. The severity levels are: 'emergency': The notification indicates that a devastating failure has occurred; the system or service is unusable. Immediate operator intervention is required. 'alert': The notification indicates that a devastating failure is imminent that will render the system unusable. Immediate operator attention is necessary. 'critical': The notification indicates that a service impacting failure is likely to occur soon; an error has occurred that was not appropriately handled by the system. Operator attention is needed as soon as possible. 'error': The notification contains important operational state information and may indicate that the system has experienced a temporary impairment or an error that was appropriately handled by the system. An operator should review the notification soon to determine if action is needed. 'warning': The notification contains important operational state information that may be a precursor to an error occurrence. An operator should review the notification soon to determine if action is needed. 'notice': The notification contains health or operational state information that may be pertinent to the health of the system but does not require the attention of the administrator at this time. 'informational': The notification contains interesting system-level information that is valuable to an administrator, however, the event itself does not indicate a failure or impairment condition. 'debug': The notification provides supplemental information that may be beneficial toward diagnosing or resolving a problem but does not in itself provide operational health status.")
_CmmcaEventTimestamp_Type = DateAndTime
_CmmcaEventTimestamp_Object = MibScalar
cmmcaEventTimestamp = _CmmcaEventTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 7, 7),
    _CmmcaEventTimestamp_Type()
)
cmmcaEventTimestamp.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmmcaEventTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEventTimestamp.setDescription("The event time stamp object specifies the date and time that the notification was generated on the originating device.")
_CmmcaEventText_Type = SnmpAdminString
_CmmcaEventText_Object = MibScalar
cmmcaEventText = _CmmcaEventText_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 1, 7, 8),
    _CmmcaEventText_Type()
)
cmmcaEventText.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmmcaEventText.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaEventText.setDescription("The event text is the full text of the notification. This text includes a description of the event that was generated, component state information and potentially a brief description of administrative action that may be necessary to correct the condition that caused the event to occur.")
_CiscoMmodalContactAppsMIBConform_ObjectIdentity = ObjectIdentity
ciscoMmodalContactAppsMIBConform = _CiscoMmodalContactAppsMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2)
)
_CiscoMmodalContactAppsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoMmodalContactAppsMIBCompliances = _CiscoMmodalContactAppsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 1)
)
_CiscoMmodalContactAppsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoMmodalContactAppsMIBGroups = _CiscoMmodalContactAppsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2)
)

# Managed Objects groups

cmmcaGeneralInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 1)
)
cmmcaGeneralInfoGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServerName"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaDescription"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaVersion"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaStartTime"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaTimeZoneName"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaTimeZoneOffsetHours"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaTimeZoneOffsetMinutes"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaOpsConsoleURL"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaLocalDeviceType"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEnableNotifications"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaDeviceName"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaDeviceDescription"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaDeviceType"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaDeviceStatus"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaDeviceInetAddressType"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaDeviceInetAddress"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaClusterId"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaNextNodeName"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaNextNodeType"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaNextNodeIpAddr"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaNextNodeIpAddrType"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaNextNodeStatus"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaSystemConditionStatus"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaSystemStatus"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaSystemConditionId"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaSystemConditionSeverity"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaSystemConditionDescription"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaSystemConditionTimeStamp"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaSystemConditionMessage"))
)
if mibBuilder.loadTexts:
    cmmcaGeneralInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaGeneralInfoGroup.setDescription("The general info group defines the general CUEA objects. All servers will populate these objects.")

cmmcaLicenseInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 2)
)
cmmcaLicenseInfoGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRtLicensesAvailable"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaTotalLicensesConfigured"))
)
if mibBuilder.loadTexts:
    cmmcaLicenseInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaLicenseInfoGroup.setDescription("The licensing information group defines the set of objects for the licensing system. All runtime servers will populate these objects.")

cmmcaThreadPoolGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 3)
)
cmmcaThreadPoolGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaTPoolRtIdleThreads"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaTPoolRtRunningThreads"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaTPoolRtCoreThreads"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaTPoolRtMaxThreadsAvail"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaTPoolRtMaxThreadsUsed"))
)
if mibBuilder.loadTexts:
    cmmcaThreadPoolGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaThreadPoolGroup.setDescription("The thread pool information group defines the set of objects for the thread pools. All servers will populate these objects.")

cmmcaRuntimeInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 4)
)
cmmcaRuntimeInfoGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEnvRtMaxMemUsed"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEnvRtCurrMemUsed"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEnvRtMaxMemAvail"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEnvRtCurrMemAvail"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEnvRtCurrThreadsInUse"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEnvMaxThreadsUsed"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEnvRtUpTime"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRtMsgQMemPercentUsage"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMaxMsgQMemAvail"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRtCongested"))
)
if mibBuilder.loadTexts:
    cmmcaRuntimeInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRuntimeInfoGroup.setDescription("The RuntimeInfo group defines the set of objects for the Runtime info. All servers will populate these objects.")

cmmcaServiceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 5)
)
cmmcaServiceGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceType"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceName"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceStatus"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceIntPeriod"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRtRoutingDomain"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRtLogLevel"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRtTraceMask"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRtMessageThroughput"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRtUptime"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRtMsgReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMaxThreadsAvailable"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRtThreadsInUse"))
)
if mibBuilder.loadTexts:
    cmmcaServiceGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaServiceGroup.setDescription("The Service group defines the set of objects for the various applicationServices. All servers will populate these objects.")

cmmcaRmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 6)
)
cmmcaRmGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRmRtAgentsLoggedIn"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRmRtAgentsOnCalls"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRmRtAgentsReserved"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRmRtAgentsWrapUp"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRmRtAgentsReady"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRmRtAgentsNoQueue"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRmAggNumOffersAccept"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRmIntNumOffersAccept"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRmAggNumOffersReject"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRmIntNumOffersReject"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRmAggNumOffersTimedOut"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRmIntNumOffersTimedOut"))
)
if mibBuilder.loadTexts:
    cmmcaRmGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRmGroup.setDescription("The Rm group defines the set of objects for the resource manager service. All runtime servers will populate these objects.")

cmmcaCmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 7)
)
cmmcaCmGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmRtNumActiveCalls"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmRtNumCallTrying"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmRtNumCallRingBack"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmRtNumCallConnecting"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmRtNumCallConnected"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmAggNumCallArrivals"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmIntNumCallArrivals"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmRtNumCallRejecting"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmRtNumCallTransferring"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmRtNumCallTerminating"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmAggAvgCallDurationTime"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmIntAvgCallDurationTime"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmAggMaxCallDurationTime"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmIntMaxCallDurationTime"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmAggMaxCallDurationTimeDt"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmIntMaxCallDurationTimeDt"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmAggAvgCallInQueueTime"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmIntAvgCallInQueueTime"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmAggMaxCallInQueueTime"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmIntMaxCallInQueueTime"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmAggMaxCallInQueueTimeDt"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmIntMaxCallInQueueTimeDt"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmAggAvgCallArrivalRate"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmAggMaxCallArrivalRate"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmAggMaxCallArrivalRateDt"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmRtNumCallInitial"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmIntAvgCallArrivalRate"))
)
if mibBuilder.loadTexts:
    cmmcaCmGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaCmGroup.setDescription("The Cm group defines the set of objects for the Contact Manager service. All runtime servers will populate these objects.")

cmmcaRdaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 8)
)
cmmcaRdaGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRdaAggNumMsgProc"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRdaIntNumMsgProc"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRdaAggNumSuccessPresenceNotifications"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRdaIntNumSuccessPresenceNotifications"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRdaRtNumActiveClients"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRdaRtNumOutStandingOfferTasks"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRdaAggNumUnSuccessPresenceNotifications"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRdaIntNumUnSuccessPresenceNotifications"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRdaRtNumInactiveClients"))
)
if mibBuilder.loadTexts:
    cmmcaRdaGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRdaGroup.setDescription("The Rda group defines the set of objects for the Resource desktop Adapter service. All runtime servers will populate these objects.")

cmmcaBreGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 9)
)
cmmcaBreGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreAggLoadedScripts"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreAggDistinctScripts"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreRtActiveScripts"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreRtCurrentInstances"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreAggMaxConcurrentInstances"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreIntMaxConcurrentInstances"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreAggMaxConcurrentInstancesDt"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreIntMaxConcurrentInstancesDt"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreAggAvgConcurrentInstances"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreIntAvgConcurrentInstances"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreAggTotalInstanceInitiations"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreIntTotalInstanceInitiations"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreAggTotalContactInstanceInitiations"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreIntTotalContactInstanceInitiations"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreAggTotalResourceInstanceInitiations"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreIntTotalResourceInstanceInitiations"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreAggTotalInstanceTerminations"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreIntTotalInstanceTerminations"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreAggTotalContactInstanceTerminations"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreIntTotalContactInstanceTerminations"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreAggTotalResourceInstanceTerminations"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreIntTotalResourceInstanceTerminations"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreAggTotalAbnormalEndings"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreIntTotalAbnormalEndings"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreAggTotalAbnormalContactEndings"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreIntTotalAbnormalContactEndings"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreAggTotalAbnormalResourceEndings"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreIntTotalAbnormalResourceEndings"))
)
if mibBuilder.loadTexts:
    cmmcaBreGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaBreGroup.setDescription("The Bre group defines the set of objects for the Business Rule Engine service. All runtime servers will populate these objects.")

cmmcaWaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 10)
)
cmmcaWaGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtAssignmentQueCount"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtAttributeDefCount"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtSelectionStrategyCount"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtSkillCount"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggTotalConfigErrors"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggCancelResourceRequestReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggResourceRequestReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggResourceResponseSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggCancelWorkRequestReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggOfferTaskAcceptedSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggOfferTaskCancelledSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggOfferTaskResponseReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggOfferTaskSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggResyncResourceResponseAckSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggResyncResourceResponseReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggResyncResourceSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggWorkRequestReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggQueueEventSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggWorkRequestCanceledSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggWRIFailureResponseSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggRRIFailureResponseSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggResourceResponseCanceledSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggCancelQueueEventSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaAggMessageSentError"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtResourceCriteriaCount"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtSelectionStrategyAttrCount"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtAttributeCriteriaCount"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtResourceCount"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtAttributeValueCount"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtSkillCompetencyCount"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtResourceMemberCount"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtTotalResourceCount"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtTotalContactCount"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtTotalResourceManagerCount"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaRtTotalContactManagerCount"))
)
if mibBuilder.loadTexts:
    cmmcaWaGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaWaGroup.setDescription("The Wa group defines the set of objects for the Work Assigner service. All runtime servers will populate these objects.")

cmmcaMpaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 11)
)
cmmcaMpaGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggNewCalls"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggConnectsRcv"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggAvgLatency"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggFailedInvites"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggFailedReinvites"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggTotalCalls"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaRtIncomingCalls"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaRtOutgoingCalls"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaRtActiveClientSessions"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggTotalClientsRegistered"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggInstantMessagesSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggInstantMessagesReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggPresenceUpdatesReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggPresenceUpdatesBytesRcv"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaRtActiveRegisteredSipAddresses"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaRtActiveSipControlAddresses"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaRtActiveIMAddresses"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaRtActiveMonitoredPresenceAddresses"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggTotalRegisteredSipAddresses"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggTotalSipControlAddressesRegistered"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggTotalIMAddressesRegistered"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaAggTotalMonitoredPresenceAddressesRegistered"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaRtActiveInteractions"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaRtActivePublishAddresses"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaRtTotalPublishAddressesRegistered"))
)
if mibBuilder.loadTexts:
    cmmcaMpaGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaMpaGroup.setDescription("The Mpa group defines the set of objects for the Media Platform adapter service. All runtime servers will populate these objects.")

cmmcaRaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 12)
)
cmmcaRaGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggMsgReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggMsgSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggContactDetailMesgReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggContactDetailMesgDispatched"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggContactDetailAttribMsgDispatched"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggContactSegDetailMsgReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggContactSegDetailMesgDispatched"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggContactSegMediaDetailMsgDispatched"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggResourceTaskDetailMsgReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggResourceTaskDetailMsgDispatched"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggTaskStateChangeMsgReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggResourceStateChngMesgReceived"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggResourceStateChngMsgDispatched"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggVersionResponseRecieved"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggVersionRequestDispatched"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaAggNodeSyncDispatched"))
)
if mibBuilder.loadTexts:
    cmmcaRaGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRaGroup.setDescription("The Ra group defines the set of objects for the Reporting Adapter service. All runtime servers will populate these objects.")

cmmcaRsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 13)
)
cmmcaRsGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsAggTotalContactDetailRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsAggTotalContactDetailAttributeRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsAggTotalContactSegmentDetailRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsAggTotalResourceTaskDetailRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsAggTotalResourceEventDetailRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsAggTotalAssignmentQueDetailRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsAggTotalAssignmentQueAttribRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsAggTotalContactSegmentMediaDetailRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsAggTotalDBWrites"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsIntContactDetailRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsIntContactDetailAttribRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsIntContactSegmentDetailRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsIntResourceTaskDetailRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsIntResourceEventDetailRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsIntAssignmentQueDetailRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsIntAssignmentQueAttribRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsIntContactSegmentMediaDetailRecords"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsIntDBWrites"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsRtDBStatus"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsRtNumberActiveDBUserSessions"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsDBSizeAllocated"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsRtDBSpaceUsed"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsRtDBSpaceFree"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsRtDBPercentUsed"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsRtDBPercentFree"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsRtTransactionLogSize"))
)
if mibBuilder.loadTexts:
    cmmcaRsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaRsGroup.setDescription("The Rs group defines the set of objects for the Reporting Subsystem service. All reporting servers will populate these objects.")

cmmcaIcmgwGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 14)
)
cmmcaIcmgwGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwAggSocketConnects"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwAggSocketDisconnects"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwAggACMIBytesSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwAggACMIBytesRcvd"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwAggACMIMsgsSent"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwAggACMIMsgsRcvd"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwRtACMIOutQueueDepth"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwRtACMIOutQueueWait"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwRtAgentsMonitored"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwRtAqsMonitored"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwRtRoutesMonitored"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwRtPendingQueryAgentStateDlgs"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwRtPendingGetContactDetailDlgs"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwAggQueryAgentStateTimeouts"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwAggGetContactDetailTimeouts"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwRtQueryAgentStateDelay"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwRtGetContactDetailDelay"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaIcmgwRtPendingCallTermEvents"))
)
if mibBuilder.loadTexts:
    cmmcaIcmgwGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaIcmgwGroup.setDescription("The Icmgw group defines the set of objects for the ICMGW service. All runtime servers will populate these objects.")

cmmcaNotificationInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 15)
)
cmmcaNotificationInfoGroup.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventMessageId"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventHostName"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventAppName"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventMessageName"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventState"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventSeverity"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventTimestamp"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventText"))
)
if mibBuilder.loadTexts:
    cmmcaNotificationInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmmcaNotificationInfoGroup.setDescription("This group defines the set of Notification objects for CUEA.")


# Notification objects

cmmcaMIBEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 0, 1)
)
cmmcaMIBEvent.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventMessageId"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventHostName"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventAppName"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventMessageName"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventState"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventSeverity"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventTimestamp"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventText"))
)
if mibBuilder.loadTexts:
    cmmcaMIBEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmmcaMIBEvent.setDescription("An event is a notification that is sent by a functional service of the CUEA application. Notifications are sent by CUEA when unusual conditions occur that potentially, can affect the functioning of a service in CUEA. Each Notification describes the operation state information of a service when such service impacting conditions occur.")


# Notifications groups

cmmcaEventsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 2, 16)
)
cmmcaEventsGroup.setObjects(
    ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMIBEvent")
)
if mibBuilder.loadTexts:
    cmmcaEventsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmmcaEventsGroup.setDescription("This group defines the notification types defined in this MIB.")


# Agent capabilities


# Module compliance

ciscoMmodalContactAppsMIBComplianceRev = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 664, 2, 1, 1)
)
ciscoMmodalContactAppsMIBComplianceRev.setObjects(
      *(("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaGeneralInfoGroup"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaLicenseInfoGroup"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaThreadPoolGroup"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRuntimeInfoGroup"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaServiceGroup"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRmGroup"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaCmGroup"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRdaGroup"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaBreGroup"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaWaGroup"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaMpaGroup"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRaGroup"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaRsGroup"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaNotificationInfoGroup"),
        ("CISCO-MMODAL-CONTACT-APPS-MIB", "cmmcaEventsGroup"))
)
if mibBuilder.loadTexts:
    ciscoMmodalContactAppsMIBComplianceRev.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoMmodalContactAppsMIBComplianceRev.setDescription("This object is the compliance statement for entities which implement the Cisco MultiModal Contact Apps MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MMODAL-CONTACT-APPS-MIB",
    **{"CmmcaIndex": CmmcaIndex,
       "CmmcaServiceType": CmmcaServiceType,
       "CmmcaServiceStatus": CmmcaServiceStatus,
       "CmmcaNextNodeStatus": CmmcaNextNodeStatus,
       "CmmcaConditionStatus": CmmcaConditionStatus,
       "CmmcaSystemConditionStatus": CmmcaSystemConditionStatus,
       "CmmcaSeverityLevel": CmmcaSeverityLevel,
       "ciscoMmodalContactAppsMIB": ciscoMmodalContactAppsMIB,
       "ciscoMmodalContactAppsMIBNotifs": ciscoMmodalContactAppsMIBNotifs,
       "cmmcaMIBEvent": cmmcaMIBEvent,
       "ciscoMmodalContactAppsMIBObjects": ciscoMmodalContactAppsMIBObjects,
       "cmmcaGeneralInfo": cmmcaGeneralInfo,
       "cmmcaServerName": cmmcaServerName,
       "cmmcaDescription": cmmcaDescription,
       "cmmcaVersion": cmmcaVersion,
       "cmmcaStartTime": cmmcaStartTime,
       "cmmcaTimeZoneName": cmmcaTimeZoneName,
       "cmmcaTimeZoneOffsetHours": cmmcaTimeZoneOffsetHours,
       "cmmcaTimeZoneOffsetMinutes": cmmcaTimeZoneOffsetMinutes,
       "cmmcaOpsConsoleURL": cmmcaOpsConsoleURL,
       "cmmcaLocalDeviceType": cmmcaLocalDeviceType,
       "cmmcaEnableNotifications": cmmcaEnableNotifications,
       "cmmcaSystemConditionStatus": cmmcaSystemConditionStatus,
       "cmmcaSystemStatus": cmmcaSystemStatus,
       "cmmcaClusterInfoTable": cmmcaClusterInfoTable,
       "cmmcaClusterInfoEntry": cmmcaClusterInfoEntry,
       "cmmcaDeviceIndex": cmmcaDeviceIndex,
       "cmmcaDeviceName": cmmcaDeviceName,
       "cmmcaDeviceDescription": cmmcaDeviceDescription,
       "cmmcaDeviceType": cmmcaDeviceType,
       "cmmcaDeviceStatus": cmmcaDeviceStatus,
       "cmmcaDeviceInetAddressType": cmmcaDeviceInetAddressType,
       "cmmcaDeviceInetAddress": cmmcaDeviceInetAddress,
       "cmmcaClusterId": cmmcaClusterId,
       "cmmcaNextNodeTable": cmmcaNextNodeTable,
       "cmmcaNextNodeEntry": cmmcaNextNodeEntry,
       "cmmcaNextNodeIndex": cmmcaNextNodeIndex,
       "cmmcaNextNodeName": cmmcaNextNodeName,
       "cmmcaNextNodeType": cmmcaNextNodeType,
       "cmmcaNextNodeIpAddrType": cmmcaNextNodeIpAddrType,
       "cmmcaNextNodeIpAddr": cmmcaNextNodeIpAddr,
       "cmmcaNextNodeStatus": cmmcaNextNodeStatus,
       "cmmcaSystemConditionTable": cmmcaSystemConditionTable,
       "cmmcaSystemConditionEntry": cmmcaSystemConditionEntry,
       "cmmcaSystemConditionIndex": cmmcaSystemConditionIndex,
       "cmmcaSystemConditionId": cmmcaSystemConditionId,
       "cmmcaSystemConditionSeverity": cmmcaSystemConditionSeverity,
       "cmmcaSystemConditionDescription": cmmcaSystemConditionDescription,
       "cmmcaSystemConditionTimeStamp": cmmcaSystemConditionTimeStamp,
       "cmmcaSystemConditionMessage": cmmcaSystemConditionMessage,
       "cmmcaLicenseInfo": cmmcaLicenseInfo,
       "cmmcaRtLicensesAvailable": cmmcaRtLicensesAvailable,
       "cmmcaTotalLicensesConfigured": cmmcaTotalLicensesConfigured,
       "cmmcaThreadPool": cmmcaThreadPool,
       "cmmcaTPoolRtIdleThreads": cmmcaTPoolRtIdleThreads,
       "cmmcaTPoolRtRunningThreads": cmmcaTPoolRtRunningThreads,
       "cmmcaTPoolRtCoreThreads": cmmcaTPoolRtCoreThreads,
       "cmmcaTPoolRtMaxThreadsAvail": cmmcaTPoolRtMaxThreadsAvail,
       "cmmcaTPoolRtMaxThreadsUsed": cmmcaTPoolRtMaxThreadsUsed,
       "cmmcaRuntimeInfo": cmmcaRuntimeInfo,
       "cmmcaEnvRtMaxMemUsed": cmmcaEnvRtMaxMemUsed,
       "cmmcaEnvRtCurrMemUsed": cmmcaEnvRtCurrMemUsed,
       "cmmcaEnvRtMaxMemAvail": cmmcaEnvRtMaxMemAvail,
       "cmmcaEnvRtCurrMemAvail": cmmcaEnvRtCurrMemAvail,
       "cmmcaEnvRtCurrThreadsInUse": cmmcaEnvRtCurrThreadsInUse,
       "cmmcaEnvMaxThreadsUsed": cmmcaEnvMaxThreadsUsed,
       "cmmcaEnvRtUpTime": cmmcaEnvRtUpTime,
       "cmmcaRtMsgQMemPercentUsage": cmmcaRtMsgQMemPercentUsage,
       "cmmcaMaxMsgQMemAvail": cmmcaMaxMsgQMemAvail,
       "cmmcaRtCongested": cmmcaRtCongested,
       "cmmcaServices": cmmcaServices,
       "cmmcaServiceTable": cmmcaServiceTable,
       "cmmcaServiceEntry": cmmcaServiceEntry,
       "cmmcaServiceIndex": cmmcaServiceIndex,
       "cmmcaServiceType": cmmcaServiceType,
       "cmmcaServiceName": cmmcaServiceName,
       "cmmcaServiceStatus": cmmcaServiceStatus,
       "cmmcaServiceIntPeriod": cmmcaServiceIntPeriod,
       "cmmcaRtRoutingDomain": cmmcaRtRoutingDomain,
       "cmmcaRtLogLevel": cmmcaRtLogLevel,
       "cmmcaRtTraceMask": cmmcaRtTraceMask,
       "cmmcaRtMessageThroughput": cmmcaRtMessageThroughput,
       "cmmcaRtUptime": cmmcaRtUptime,
       "cmmcaRtMsgReceived": cmmcaRtMsgReceived,
       "cmmcaMaxThreadsAvailable": cmmcaMaxThreadsAvailable,
       "cmmcaRtThreadsInUse": cmmcaRtThreadsInUse,
       "cmmcaServiceInfo": cmmcaServiceInfo,
       "cmmcaRmTable": cmmcaRmTable,
       "cmmcaRmEntry": cmmcaRmEntry,
       "cmmcaRmRtAgentsLoggedIn": cmmcaRmRtAgentsLoggedIn,
       "cmmcaRmRtAgentsOnCalls": cmmcaRmRtAgentsOnCalls,
       "cmmcaRmRtAgentsReserved": cmmcaRmRtAgentsReserved,
       "cmmcaRmRtAgentsWrapUp": cmmcaRmRtAgentsWrapUp,
       "cmmcaRmRtAgentsReady": cmmcaRmRtAgentsReady,
       "cmmcaRmRtAgentsNoQueue": cmmcaRmRtAgentsNoQueue,
       "cmmcaRmAggNumOffersAccept": cmmcaRmAggNumOffersAccept,
       "cmmcaRmIntNumOffersAccept": cmmcaRmIntNumOffersAccept,
       "cmmcaRmAggNumOffersReject": cmmcaRmAggNumOffersReject,
       "cmmcaRmIntNumOffersReject": cmmcaRmIntNumOffersReject,
       "cmmcaRmAggNumOffersTimedOut": cmmcaRmAggNumOffersTimedOut,
       "cmmcaRmIntNumOffersTimedOut": cmmcaRmIntNumOffersTimedOut,
       "cmmcaCmTable": cmmcaCmTable,
       "cmmcaCmEntry": cmmcaCmEntry,
       "cmmcaCmRtNumActiveCalls": cmmcaCmRtNumActiveCalls,
       "cmmcaCmRtNumCallTrying": cmmcaCmRtNumCallTrying,
       "cmmcaCmRtNumCallRingBack": cmmcaCmRtNumCallRingBack,
       "cmmcaCmRtNumCallConnecting": cmmcaCmRtNumCallConnecting,
       "cmmcaCmRtNumCallConnected": cmmcaCmRtNumCallConnected,
       "cmmcaCmRtNumCallInitial": cmmcaCmRtNumCallInitial,
       "cmmcaCmAggNumCallArrivals": cmmcaCmAggNumCallArrivals,
       "cmmcaCmIntNumCallArrivals": cmmcaCmIntNumCallArrivals,
       "cmmcaCmRtNumCallRejecting": cmmcaCmRtNumCallRejecting,
       "cmmcaCmRtNumCallTransferring": cmmcaCmRtNumCallTransferring,
       "cmmcaCmRtNumCallTerminating": cmmcaCmRtNumCallTerminating,
       "cmmcaCmAggAvgCallDurationTime": cmmcaCmAggAvgCallDurationTime,
       "cmmcaCmIntAvgCallDurationTime": cmmcaCmIntAvgCallDurationTime,
       "cmmcaCmAggMaxCallDurationTime": cmmcaCmAggMaxCallDurationTime,
       "cmmcaCmIntMaxCallDurationTime": cmmcaCmIntMaxCallDurationTime,
       "cmmcaCmAggMaxCallDurationTimeDt": cmmcaCmAggMaxCallDurationTimeDt,
       "cmmcaCmIntMaxCallDurationTimeDt": cmmcaCmIntMaxCallDurationTimeDt,
       "cmmcaCmAggAvgCallInQueueTime": cmmcaCmAggAvgCallInQueueTime,
       "cmmcaCmIntAvgCallInQueueTime": cmmcaCmIntAvgCallInQueueTime,
       "cmmcaCmAggMaxCallInQueueTime": cmmcaCmAggMaxCallInQueueTime,
       "cmmcaCmIntMaxCallInQueueTime": cmmcaCmIntMaxCallInQueueTime,
       "cmmcaCmAggMaxCallInQueueTimeDt": cmmcaCmAggMaxCallInQueueTimeDt,
       "cmmcaCmIntMaxCallInQueueTimeDt": cmmcaCmIntMaxCallInQueueTimeDt,
       "cmmcaCmAggAvgCallArrivalRate": cmmcaCmAggAvgCallArrivalRate,
       "cmmcaCmAggMaxCallArrivalRate": cmmcaCmAggMaxCallArrivalRate,
       "cmmcaCmAggMaxCallArrivalRateDt": cmmcaCmAggMaxCallArrivalRateDt,
       "cmmcaCmIntAvgCallArrivalRate": cmmcaCmIntAvgCallArrivalRate,
       "cmmcaRdaTable": cmmcaRdaTable,
       "cmmcaRdaEntry": cmmcaRdaEntry,
       "cmmcaRdaAggNumMsgProc": cmmcaRdaAggNumMsgProc,
       "cmmcaRdaIntNumMsgProc": cmmcaRdaIntNumMsgProc,
       "cmmcaRdaAggNumSuccessPresenceNotifications": cmmcaRdaAggNumSuccessPresenceNotifications,
       "cmmcaRdaIntNumSuccessPresenceNotifications": cmmcaRdaIntNumSuccessPresenceNotifications,
       "cmmcaRdaRtNumActiveClients": cmmcaRdaRtNumActiveClients,
       "cmmcaRdaRtNumOutStandingOfferTasks": cmmcaRdaRtNumOutStandingOfferTasks,
       "cmmcaRdaAggNumUnSuccessPresenceNotifications": cmmcaRdaAggNumUnSuccessPresenceNotifications,
       "cmmcaRdaIntNumUnSuccessPresenceNotifications": cmmcaRdaIntNumUnSuccessPresenceNotifications,
       "cmmcaRdaRtNumInactiveClients": cmmcaRdaRtNumInactiveClients,
       "cmmcaBreTable": cmmcaBreTable,
       "cmmcaBreEntry": cmmcaBreEntry,
       "cmmcaBreAggLoadedScripts": cmmcaBreAggLoadedScripts,
       "cmmcaBreAggDistinctScripts": cmmcaBreAggDistinctScripts,
       "cmmcaBreRtActiveScripts": cmmcaBreRtActiveScripts,
       "cmmcaBreRtCurrentInstances": cmmcaBreRtCurrentInstances,
       "cmmcaBreAggMaxConcurrentInstances": cmmcaBreAggMaxConcurrentInstances,
       "cmmcaBreIntMaxConcurrentInstances": cmmcaBreIntMaxConcurrentInstances,
       "cmmcaBreAggMaxConcurrentInstancesDt": cmmcaBreAggMaxConcurrentInstancesDt,
       "cmmcaBreIntMaxConcurrentInstancesDt": cmmcaBreIntMaxConcurrentInstancesDt,
       "cmmcaBreAggAvgConcurrentInstances": cmmcaBreAggAvgConcurrentInstances,
       "cmmcaBreIntAvgConcurrentInstances": cmmcaBreIntAvgConcurrentInstances,
       "cmmcaBreAggTotalInstanceInitiations": cmmcaBreAggTotalInstanceInitiations,
       "cmmcaBreIntTotalInstanceInitiations": cmmcaBreIntTotalInstanceInitiations,
       "cmmcaBreAggTotalContactInstanceInitiations": cmmcaBreAggTotalContactInstanceInitiations,
       "cmmcaBreIntTotalContactInstanceInitiations": cmmcaBreIntTotalContactInstanceInitiations,
       "cmmcaBreAggTotalResourceInstanceInitiations": cmmcaBreAggTotalResourceInstanceInitiations,
       "cmmcaBreIntTotalResourceInstanceInitiations": cmmcaBreIntTotalResourceInstanceInitiations,
       "cmmcaBreAggTotalInstanceTerminations": cmmcaBreAggTotalInstanceTerminations,
       "cmmcaBreIntTotalInstanceTerminations": cmmcaBreIntTotalInstanceTerminations,
       "cmmcaBreAggTotalContactInstanceTerminations": cmmcaBreAggTotalContactInstanceTerminations,
       "cmmcaBreIntTotalContactInstanceTerminations": cmmcaBreIntTotalContactInstanceTerminations,
       "cmmcaBreAggTotalResourceInstanceTerminations": cmmcaBreAggTotalResourceInstanceTerminations,
       "cmmcaBreIntTotalResourceInstanceTerminations": cmmcaBreIntTotalResourceInstanceTerminations,
       "cmmcaBreAggTotalAbnormalEndings": cmmcaBreAggTotalAbnormalEndings,
       "cmmcaBreIntTotalAbnormalEndings": cmmcaBreIntTotalAbnormalEndings,
       "cmmcaBreAggTotalAbnormalContactEndings": cmmcaBreAggTotalAbnormalContactEndings,
       "cmmcaBreIntTotalAbnormalContactEndings": cmmcaBreIntTotalAbnormalContactEndings,
       "cmmcaBreAggTotalAbnormalResourceEndings": cmmcaBreAggTotalAbnormalResourceEndings,
       "cmmcaBreIntTotalAbnormalResourceEndings": cmmcaBreIntTotalAbnormalResourceEndings,
       "cmmcaWaTable": cmmcaWaTable,
       "cmmcaWaEntry": cmmcaWaEntry,
       "cmmcaWaRtAssignmentQueCount": cmmcaWaRtAssignmentQueCount,
       "cmmcaWaRtAttributeDefCount": cmmcaWaRtAttributeDefCount,
       "cmmcaWaRtSelectionStrategyCount": cmmcaWaRtSelectionStrategyCount,
       "cmmcaWaRtSkillCount": cmmcaWaRtSkillCount,
       "cmmcaWaAggTotalConfigErrors": cmmcaWaAggTotalConfigErrors,
       "cmmcaWaAggCancelResourceRequestReceived": cmmcaWaAggCancelResourceRequestReceived,
       "cmmcaWaAggResourceRequestReceived": cmmcaWaAggResourceRequestReceived,
       "cmmcaWaAggResourceResponseSent": cmmcaWaAggResourceResponseSent,
       "cmmcaWaAggCancelWorkRequestReceived": cmmcaWaAggCancelWorkRequestReceived,
       "cmmcaWaAggOfferTaskAcceptedSent": cmmcaWaAggOfferTaskAcceptedSent,
       "cmmcaWaAggOfferTaskCancelledSent": cmmcaWaAggOfferTaskCancelledSent,
       "cmmcaWaAggOfferTaskResponseReceived": cmmcaWaAggOfferTaskResponseReceived,
       "cmmcaWaAggOfferTaskSent": cmmcaWaAggOfferTaskSent,
       "cmmcaWaAggResyncResourceResponseAckSent": cmmcaWaAggResyncResourceResponseAckSent,
       "cmmcaWaAggResyncResourceResponseReceived": cmmcaWaAggResyncResourceResponseReceived,
       "cmmcaWaAggResyncResourceSent": cmmcaWaAggResyncResourceSent,
       "cmmcaWaAggWorkRequestReceived": cmmcaWaAggWorkRequestReceived,
       "cmmcaWaAggQueueEventSent": cmmcaWaAggQueueEventSent,
       "cmmcaWaAggWorkRequestCanceledSent": cmmcaWaAggWorkRequestCanceledSent,
       "cmmcaWaAggWRIFailureResponseSent": cmmcaWaAggWRIFailureResponseSent,
       "cmmcaWaAggRRIFailureResponseSent": cmmcaWaAggRRIFailureResponseSent,
       "cmmcaWaAggResourceResponseCanceledSent": cmmcaWaAggResourceResponseCanceledSent,
       "cmmcaWaAggCancelQueueEventSent": cmmcaWaAggCancelQueueEventSent,
       "cmmcaWaAggMessageSentError": cmmcaWaAggMessageSentError,
       "cmmcaWaRtResourceCriteriaCount": cmmcaWaRtResourceCriteriaCount,
       "cmmcaWaRtSelectionStrategyAttrCount": cmmcaWaRtSelectionStrategyAttrCount,
       "cmmcaWaRtAttributeCriteriaCount": cmmcaWaRtAttributeCriteriaCount,
       "cmmcaWaRtResourceCount": cmmcaWaRtResourceCount,
       "cmmcaWaRtAttributeValueCount": cmmcaWaRtAttributeValueCount,
       "cmmcaWaRtSkillCompetencyCount": cmmcaWaRtSkillCompetencyCount,
       "cmmcaWaRtResourceMemberCount": cmmcaWaRtResourceMemberCount,
       "cmmcaWaRtTotalResourceCount": cmmcaWaRtTotalResourceCount,
       "cmmcaWaRtTotalContactCount": cmmcaWaRtTotalContactCount,
       "cmmcaWaRtTotalResourceManagerCount": cmmcaWaRtTotalResourceManagerCount,
       "cmmcaWaRtTotalContactManagerCount": cmmcaWaRtTotalContactManagerCount,
       "cmmcaMpaTable": cmmcaMpaTable,
       "cmmcaMpaEntry": cmmcaMpaEntry,
       "cmmcaMpaAggNewCalls": cmmcaMpaAggNewCalls,
       "cmmcaMpaAggConnectsRcv": cmmcaMpaAggConnectsRcv,
       "cmmcaMpaAggAvgLatency": cmmcaMpaAggAvgLatency,
       "cmmcaMpaAggFailedInvites": cmmcaMpaAggFailedInvites,
       "cmmcaMpaAggFailedReinvites": cmmcaMpaAggFailedReinvites,
       "cmmcaMpaAggTotalCalls": cmmcaMpaAggTotalCalls,
       "cmmcaMpaRtIncomingCalls": cmmcaMpaRtIncomingCalls,
       "cmmcaMpaRtOutgoingCalls": cmmcaMpaRtOutgoingCalls,
       "cmmcaMpaRtActiveClientSessions": cmmcaMpaRtActiveClientSessions,
       "cmmcaMpaAggTotalClientsRegistered": cmmcaMpaAggTotalClientsRegistered,
       "cmmcaMpaAggInstantMessagesSent": cmmcaMpaAggInstantMessagesSent,
       "cmmcaMpaAggInstantMessagesReceived": cmmcaMpaAggInstantMessagesReceived,
       "cmmcaMpaAggPresenceUpdatesReceived": cmmcaMpaAggPresenceUpdatesReceived,
       "cmmcaMpaAggPresenceUpdatesBytesRcv": cmmcaMpaAggPresenceUpdatesBytesRcv,
       "cmmcaMpaRtActiveRegisteredSipAddresses": cmmcaMpaRtActiveRegisteredSipAddresses,
       "cmmcaMpaRtActiveSipControlAddresses": cmmcaMpaRtActiveSipControlAddresses,
       "cmmcaMpaRtActiveIMAddresses": cmmcaMpaRtActiveIMAddresses,
       "cmmcaMpaRtActiveMonitoredPresenceAddresses": cmmcaMpaRtActiveMonitoredPresenceAddresses,
       "cmmcaMpaAggTotalRegisteredSipAddresses": cmmcaMpaAggTotalRegisteredSipAddresses,
       "cmmcaMpaAggTotalSipControlAddressesRegistered": cmmcaMpaAggTotalSipControlAddressesRegistered,
       "cmmcaMpaAggTotalIMAddressesRegistered": cmmcaMpaAggTotalIMAddressesRegistered,
       "cmmcaMpaAggTotalMonitoredPresenceAddressesRegistered": cmmcaMpaAggTotalMonitoredPresenceAddressesRegistered,
       "cmmcaMpaRtActiveInteractions": cmmcaMpaRtActiveInteractions,
       "cmmcaMpaRtActivePublishAddresses": cmmcaMpaRtActivePublishAddresses,
       "cmmcaMpaRtTotalPublishAddressesRegistered": cmmcaMpaRtTotalPublishAddressesRegistered,
       "cmmcaRaTable": cmmcaRaTable,
       "cmmcaRaEntry": cmmcaRaEntry,
       "cmmcaRaAggMsgReceived": cmmcaRaAggMsgReceived,
       "cmmcaRaAggMsgSent": cmmcaRaAggMsgSent,
       "cmmcaRaAggContactDetailMesgReceived": cmmcaRaAggContactDetailMesgReceived,
       "cmmcaRaAggContactDetailMesgDispatched": cmmcaRaAggContactDetailMesgDispatched,
       "cmmcaRaAggContactDetailAttribMsgDispatched": cmmcaRaAggContactDetailAttribMsgDispatched,
       "cmmcaRaAggContactSegDetailMsgReceived": cmmcaRaAggContactSegDetailMsgReceived,
       "cmmcaRaAggContactSegDetailMesgDispatched": cmmcaRaAggContactSegDetailMesgDispatched,
       "cmmcaRaAggContactSegMediaDetailMsgDispatched": cmmcaRaAggContactSegMediaDetailMsgDispatched,
       "cmmcaRaAggResourceTaskDetailMsgReceived": cmmcaRaAggResourceTaskDetailMsgReceived,
       "cmmcaRaAggResourceTaskDetailMsgDispatched": cmmcaRaAggResourceTaskDetailMsgDispatched,
       "cmmcaRaAggTaskStateChangeMsgReceived": cmmcaRaAggTaskStateChangeMsgReceived,
       "cmmcaRaAggResourceStateChngMesgReceived": cmmcaRaAggResourceStateChngMesgReceived,
       "cmmcaRaAggResourceStateChngMsgDispatched": cmmcaRaAggResourceStateChngMsgDispatched,
       "cmmcaRaAggVersionResponseRecieved": cmmcaRaAggVersionResponseRecieved,
       "cmmcaRaAggVersionRequestDispatched": cmmcaRaAggVersionRequestDispatched,
       "cmmcaRaAggNodeSyncDispatched": cmmcaRaAggNodeSyncDispatched,
       "cmmcaRsTable": cmmcaRsTable,
       "cmmcaRsEntry": cmmcaRsEntry,
       "cmmcaRsAggTotalContactDetailRecords": cmmcaRsAggTotalContactDetailRecords,
       "cmmcaRsAggTotalContactDetailAttributeRecords": cmmcaRsAggTotalContactDetailAttributeRecords,
       "cmmcaRsAggTotalContactSegmentDetailRecords": cmmcaRsAggTotalContactSegmentDetailRecords,
       "cmmcaRsAggTotalResourceTaskDetailRecords": cmmcaRsAggTotalResourceTaskDetailRecords,
       "cmmcaRsAggTotalResourceEventDetailRecords": cmmcaRsAggTotalResourceEventDetailRecords,
       "cmmcaRsAggTotalAssignmentQueDetailRecords": cmmcaRsAggTotalAssignmentQueDetailRecords,
       "cmmcaRsAggTotalAssignmentQueAttribRecords": cmmcaRsAggTotalAssignmentQueAttribRecords,
       "cmmcaRsAggTotalContactSegmentMediaDetailRecords": cmmcaRsAggTotalContactSegmentMediaDetailRecords,
       "cmmcaRsAggTotalDBWrites": cmmcaRsAggTotalDBWrites,
       "cmmcaRsIntContactDetailRecords": cmmcaRsIntContactDetailRecords,
       "cmmcaRsIntContactDetailAttribRecords": cmmcaRsIntContactDetailAttribRecords,
       "cmmcaRsIntContactSegmentDetailRecords": cmmcaRsIntContactSegmentDetailRecords,
       "cmmcaRsIntResourceTaskDetailRecords": cmmcaRsIntResourceTaskDetailRecords,
       "cmmcaRsIntResourceEventDetailRecords": cmmcaRsIntResourceEventDetailRecords,
       "cmmcaRsIntAssignmentQueDetailRecords": cmmcaRsIntAssignmentQueDetailRecords,
       "cmmcaRsIntAssignmentQueAttribRecords": cmmcaRsIntAssignmentQueAttribRecords,
       "cmmcaRsIntContactSegmentMediaDetailRecords": cmmcaRsIntContactSegmentMediaDetailRecords,
       "cmmcaRsIntDBWrites": cmmcaRsIntDBWrites,
       "cmmcaRsRtDBStatus": cmmcaRsRtDBStatus,
       "cmmcaRsRtNumberActiveDBUserSessions": cmmcaRsRtNumberActiveDBUserSessions,
       "cmmcaRsDBSizeAllocated": cmmcaRsDBSizeAllocated,
       "cmmcaRsRtDBSpaceUsed": cmmcaRsRtDBSpaceUsed,
       "cmmcaRsRtDBSpaceFree": cmmcaRsRtDBSpaceFree,
       "cmmcaRsRtDBPercentUsed": cmmcaRsRtDBPercentUsed,
       "cmmcaRsRtDBPercentFree": cmmcaRsRtDBPercentFree,
       "cmmcaRsRtTransactionLogSize": cmmcaRsRtTransactionLogSize,
       "cmmcaIcmgwTable": cmmcaIcmgwTable,
       "cmmcaIcmgwEntry": cmmcaIcmgwEntry,
       "cmmcaIcmgwAggSocketConnects": cmmcaIcmgwAggSocketConnects,
       "cmmcaIcmgwAggSocketDisconnects": cmmcaIcmgwAggSocketDisconnects,
       "cmmcaIcmgwAggACMIBytesSent": cmmcaIcmgwAggACMIBytesSent,
       "cmmcaIcmgwAggACMIBytesRcvd": cmmcaIcmgwAggACMIBytesRcvd,
       "cmmcaIcmgwAggACMIMsgsSent": cmmcaIcmgwAggACMIMsgsSent,
       "cmmcaIcmgwAggACMIMsgsRcvd": cmmcaIcmgwAggACMIMsgsRcvd,
       "cmmcaIcmgwRtACMIOutQueueDepth": cmmcaIcmgwRtACMIOutQueueDepth,
       "cmmcaIcmgwRtACMIOutQueueWait": cmmcaIcmgwRtACMIOutQueueWait,
       "cmmcaIcmgwRtAgentsMonitored": cmmcaIcmgwRtAgentsMonitored,
       "cmmcaIcmgwRtAqsMonitored": cmmcaIcmgwRtAqsMonitored,
       "cmmcaIcmgwRtRoutesMonitored": cmmcaIcmgwRtRoutesMonitored,
       "cmmcaIcmgwRtPendingQueryAgentStateDlgs": cmmcaIcmgwRtPendingQueryAgentStateDlgs,
       "cmmcaIcmgwRtPendingGetContactDetailDlgs": cmmcaIcmgwRtPendingGetContactDetailDlgs,
       "cmmcaIcmgwAggQueryAgentStateTimeouts": cmmcaIcmgwAggQueryAgentStateTimeouts,
       "cmmcaIcmgwAggGetContactDetailTimeouts": cmmcaIcmgwAggGetContactDetailTimeouts,
       "cmmcaIcmgwRtQueryAgentStateDelay": cmmcaIcmgwRtQueryAgentStateDelay,
       "cmmcaIcmgwRtGetContactDetailDelay": cmmcaIcmgwRtGetContactDetailDelay,
       "cmmcaIcmgwRtPendingCallTermEvents": cmmcaIcmgwRtPendingCallTermEvents,
       "cmmcaNotificationInfo": cmmcaNotificationInfo,
       "cmmcaEventMessageId": cmmcaEventMessageId,
       "cmmcaEventHostName": cmmcaEventHostName,
       "cmmcaEventAppName": cmmcaEventAppName,
       "cmmcaEventMessageName": cmmcaEventMessageName,
       "cmmcaEventState": cmmcaEventState,
       "cmmcaEventSeverity": cmmcaEventSeverity,
       "cmmcaEventTimestamp": cmmcaEventTimestamp,
       "cmmcaEventText": cmmcaEventText,
       "ciscoMmodalContactAppsMIBConform": ciscoMmodalContactAppsMIBConform,
       "ciscoMmodalContactAppsMIBCompliances": ciscoMmodalContactAppsMIBCompliances,
       "ciscoMmodalContactAppsMIBComplianceRev": ciscoMmodalContactAppsMIBComplianceRev,
       "ciscoMmodalContactAppsMIBGroups": ciscoMmodalContactAppsMIBGroups,
       "cmmcaGeneralInfoGroup": cmmcaGeneralInfoGroup,
       "cmmcaLicenseInfoGroup": cmmcaLicenseInfoGroup,
       "cmmcaThreadPoolGroup": cmmcaThreadPoolGroup,
       "cmmcaRuntimeInfoGroup": cmmcaRuntimeInfoGroup,
       "cmmcaServiceGroup": cmmcaServiceGroup,
       "cmmcaRmGroup": cmmcaRmGroup,
       "cmmcaCmGroup": cmmcaCmGroup,
       "cmmcaRdaGroup": cmmcaRdaGroup,
       "cmmcaBreGroup": cmmcaBreGroup,
       "cmmcaWaGroup": cmmcaWaGroup,
       "cmmcaMpaGroup": cmmcaMpaGroup,
       "cmmcaRaGroup": cmmcaRaGroup,
       "cmmcaRsGroup": cmmcaRsGroup,
       "cmmcaIcmgwGroup": cmmcaIcmgwGroup,
       "cmmcaNotificationInfoGroup": cmmcaNotificationInfoGroup,
       "cmmcaEventsGroup": cmmcaEventsGroup}
)
