# SNMP MIB module (CISCO-CVP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CVP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:21 2026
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

(InetAddressDNS,) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressDNS")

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

ciscoCvpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 590)
)
if mibBuilder.loadTexts:
    ciscoCvpMIB.setRevisions(
        ("2011-09-22 00:00",
         "2007-10-31 00:00",
         "2006-10-06 00:00",
         "2006-05-19 12:00")
    )
if mibBuilder.loadTexts:
    ciscoCvpMIB.setLastUpdated("201109220000Z")
if mibBuilder.loadTexts:
    ciscoCvpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCvpMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: ccbu-serviceability@cisco.com")
if mibBuilder.loadTexts:
    ciscoCvpMIB.setDescription("The Cisco Unified Customer Voice Portal (CVP) application integrates with both traditional time-division multiplexing (TDM) and IP-based contact centers to provide an unparalleled call management and call treatment solution with a self- service, speech-enabled Interactive Voice Rresponse (IVR) option that can use information available to customers on the corporate Web server. With support for automated speech recognition (ASR) and text- to-speech (TTS) capabilities, callers can obtain personalized answers to increasingly complex questions and can conduct business in new and innovative ways ?- all without the costs of interacting with a live agent. CVP is a distributed, self-service IVR application. The solution is comprised of a set of distinct services; each performs a specific function. The services are loosely coupled, which aides its distributed nature, and yet they are tightly integrated. Each service provides a core function and is dependent upon the other services to perform that function. A single CVP server may have one or more services installed on a single server; even in the smallest deployment scenarios, there will be at least two servers -- a call server and a Voice XML (VXML) server. The call server, whether it is a single physical server or a virtual set of servers, will include the SIP service, the IVR service and in many cases, the ICM service. Environments desiring the use of the H.323 protocol will have the H.323 service either exclusively or in concert with the SIP service available on the call server. The server providing VXML services will have the VXML server (which executes the IVR scripts, plays prompts and collects digits) and the VXML service which provides the interface between the other CVP services and the VXML server. A reporting server houses a database management system and the CVP reporting service which receives events from other CVP services and writes data to the database. The number of servers that are part of the solution will scale to the expected capacity for that deployment. For many deployments, CVP works in concert with the Cisco Unified Intelligent Contact Management (ICM) Enterprise and/or the Cisco Unified Contact Center Enterprise contact management systems. In this deployment scenario, CVP acts as a self- service and IVR platform and interfaces with the ICM for subsequent call routing, typically to a call center agent (a human resource tasked with answering inbound calls and providing services to callers). Using the aforementioned call control protocols -- SIP and H.323 -- CVP interacts with all these devices to switch the calls to the desired destination. The Cisco Unified Customer Voice Portal (CVP) Management Information Base (MIB) module defines management instrumentation for CVP services. Each distinct CVP service exposes instrumentation related to its specific function. The bulk of this instrumentation is run-time statistics that provide insight into the health, performance and capacity utilization of the CVP solution. Notifications are also a key component of this instrumentation. This MIB also defines a notification format that offers descriptive objects as well as objects that ease the task of correlating events at the management station. The MIB is structured such that at the highest level is a single generic table which enumerates the installed CVP services and provides a description of each as well as a real-time status. The index of this table is used to relate the service entry to an entry in a table of additional instrumentation that is specific to that CVP service type. There are also several groups of objects that are exposed on each CVP server regardless of the services installed. DEFINITION OF TERMS AND ACRONYMS CVP Customer Voice Portal GED-125 A messaging protocol that extends an interface to a Interactive Voice Response (IVR) (AKA Voice Response Unit (VRU)) device. The protocol allows for basic call control and running scripts on the IVR to play prompts and collect user input. IVR Interactive Voice Response JVM Java Virtual Machine OAMP Operations, Administration, Maintenance and Provisioning RTP Real-time Transport Protocol SIP Session Initiation Protocol VRU Voice Response Unit")


# Types definitions


# TEXTUAL-CONVENTIONS



class CcvpIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This syntax is used as the index into a table. A positive value is used to identify a unique entry in the table."


class CcvpServiceType(TextualConvention, Integer32):
    status = "current"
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
        *(("sip", 1),
          ("h323", 2),
          ("ivr", 3),
          ("icm", 4),
          ("reporting", 5),
          ("vxml", 6))
    )

    if mibBuilder.loadTexts:
        description = "This syntax is used to identify the type of Customer Voice Portal service. A CVP solution includes at least one, but probably multiple, of the following services. 'sip': SIP Service: The CVP SIP service acts as an active intermediary for a call, communicating with both the source and destination legs of the call, and providing 3rd party call control capabilities on behalf of a routing engine. 'h323': H.323 Voice Browser Service: The CVP H.323 service interacts with the CVP IVR service to relay call arrival, departure and transfer instructions between it and other H.323 devices in the network. 'ivr': Interactive Voice Response (IVR) Service: The CVP IVR service is responsible for creating the VXML pages which implement the CVP microapps based on instructions received from the ICM. 'icm': Intelligent Contact Management (ICM) Interface Service: The CVP ICM service is responsible for all communication between CVP components and ICM. 'reporting': Reporting Service: The CVP Reporting service receives reporting events from the CVP IVR service, the CVP SIP service, and the CVP VoiceXML service. 'vxml': Voice XML Service: The Voice XML service affords standalone applications the ability to forward reporting events to a CVP reporting server, and to make ancillary routing requests and exchange call context information with an ICM, if one is present."


class CcvpServiceStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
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
        *(("disabled", 0),
          ("starting", 1),
          ("inService", 2),
          ("inServiceWarning", 3),
          ("inServiceCritical", 4),
          ("partialService", 5),
          ("stopping", 6),
          ("stopped", 7),
          ("unknown", 8))
    )

    if mibBuilder.loadTexts:
        description = "This syntax is used to identify the run status of a Customer Voice Portal distributed service. The value shown is the result of evaluating the current run status of each of the individual elements associated with the service. 'disabled' The service has not yet begun to start up. 'starting' The service is in initialization procedure, configuring and licensing, not accepting connections yet. 'inService' The service is up and running optimally, accepting connections at full QoS (if applicable). 'inServiceWarning' The service is running sub-optimally, possibly due to poor QoS or a threshold reached; see transition reason for explanation. 'inServiceCritical' The service is running but very near to failure, similar to 'inServiceWarning' but much more dire. 'partialService' The service is no longer accepting new calls but finishes processing active calls (may be due to a loss of a dependency/ connectivity, or a shutdown request). 'stopping' The service no longer accepts new connections, lets current connections terminate gracefully. 'stopped' The service has shut down and is not processing any more calls. The process itself is terminating (doing memory cleanup, saving settings, shutting down threads, etc.). 'unknown' The status of the CVP service is unknown to the SNMP agent either because the link between the agent and the application has been broken or the agent is in the midst of refreshing service status. (A refresh typically occurs after an agent restart due to configuration changes.)"


# MIB Managed Objects in the order of their OIDs

_CiscoCvpMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCvpMIBNotifs = _CiscoCvpMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 0)
)
_CiscoCvpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCvpMIBObjects = _CiscoCvpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1)
)
_CcvpGeneralInfo_ObjectIdentity = ObjectIdentity
ccvpGeneralInfo = _CcvpGeneralInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 1)
)
_CcvpServerName_Type = InetAddressDNS
_CcvpServerName_Object = MibScalar
ccvpServerName = _CcvpServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 1, 1),
    _CcvpServerName_Type()
)
ccvpServerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpServerName.setStatus("current")
if mibBuilder.loadTexts:
    ccvpServerName.setDescription("The server name object is the fully-qualified domain name of the Customer Voice Portal server.")
_CcvpDescription_Type = SnmpAdminString
_CcvpDescription_Object = MibScalar
ccvpDescription = _CcvpDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 1, 2),
    _CcvpDescription_Type()
)
ccvpDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpDescription.setStatus("current")
if mibBuilder.loadTexts:
    ccvpDescription.setDescription("The description object holds a textual description of the Customer Voice Portal software installed on this server. This is typically the full name of the application.")
_CcvpVersion_Type = SnmpAdminString
_CcvpVersion_Object = MibScalar
ccvpVersion = _CcvpVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 1, 3),
    _CcvpVersion_Type()
)
ccvpVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVersion.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVersion.setDescription("The version object identifies the version number of the Customer Voice Portal software installed on this server.")
_CcvpStartTime_Type = DateAndTime
_CcvpStartTime_Object = MibScalar
ccvpStartTime = _CcvpStartTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 1, 4),
    _CcvpStartTime_Type()
)
ccvpStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpStartTime.setStatus("current")
if mibBuilder.loadTexts:
    ccvpStartTime.setDescription("The start time object is thedate and time that the Customer Voice Portal application was started on this server.")
_CcvpTimeZoneName_Type = SnmpAdminString
_CcvpTimeZoneName_Object = MibScalar
ccvpTimeZoneName = _CcvpTimeZoneName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 1, 5),
    _CcvpTimeZoneName_Type()
)
ccvpTimeZoneName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpTimeZoneName.setStatus("current")
if mibBuilder.loadTexts:
    ccvpTimeZoneName.setDescription("The time zone name object specifies the name of the time zone where the Customer Voice Portal server is physically located.")


class _CcvpTimeZoneOffsetHours_Type(Integer32):
    """Custom type ccvpTimeZoneOffsetHours based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-12, 12),
    )


_CcvpTimeZoneOffsetHours_Type.__name__ = "Integer32"
_CcvpTimeZoneOffsetHours_Object = MibScalar
ccvpTimeZoneOffsetHours = _CcvpTimeZoneOffsetHours_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 1, 6),
    _CcvpTimeZoneOffsetHours_Type()
)
ccvpTimeZoneOffsetHours.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpTimeZoneOffsetHours.setStatus("current")
if mibBuilder.loadTexts:
    ccvpTimeZoneOffsetHours.setUnits("hours")
if mibBuilder.loadTexts:
    ccvpTimeZoneOffsetHours.setDescription("The time zone offset hours object represents the number of hours that the local time, in the time zone where the Customer Voice Portal server is physically located, differs from Greenwich Mean Time (GMT).")


class _CcvpTimeZoneOffsetMinutes_Type(Integer32):
    """Custom type ccvpTimeZoneOffsetMinutes based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-59, 59),
    )


_CcvpTimeZoneOffsetMinutes_Type.__name__ = "Integer32"
_CcvpTimeZoneOffsetMinutes_Object = MibScalar
ccvpTimeZoneOffsetMinutes = _CcvpTimeZoneOffsetMinutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 1, 7),
    _CcvpTimeZoneOffsetMinutes_Type()
)
ccvpTimeZoneOffsetMinutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpTimeZoneOffsetMinutes.setStatus("current")
if mibBuilder.loadTexts:
    ccvpTimeZoneOffsetMinutes.setUnits("minutes")
if mibBuilder.loadTexts:
    ccvpTimeZoneOffsetMinutes.setDescription("The time zone offset minutes object represents the number of minutes that the local time, in the time zone where the Customer Voice Portal server is physically located, differs from Greenwich Mean Time (GMT). This object is combined with ccvpTimeZoneOffsetHours object to represent the local time zone's total offset from GMT.")
_CcvpOpsConsoleURL_Type = CiscoURLString
_CcvpOpsConsoleURL_Object = MibScalar
ccvpOpsConsoleURL = _CcvpOpsConsoleURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 1, 8),
    _CcvpOpsConsoleURL_Type()
)
ccvpOpsConsoleURL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpOpsConsoleURL.setStatus("current")
if mibBuilder.loadTexts:
    ccvpOpsConsoleURL.setDescription("The ops console URL object holds the URL for the Customer Voice Portal operations Console web server. The operations console offers a web-based, centralized interface for mapping and summarizing the solution network configuration, setting and displaying configuration infomration on a batch or per-node basis and storing local copies of those configurations. Other functions include troubleshooting, health monitoring and direct administration. This object offers a web navigation point from the management station (assuming a web interface) to quickly access the CVP Operations Console web server.")
_CcvpSupportToolsURL_Type = CiscoURLString
_CcvpSupportToolsURL_Object = MibScalar
ccvpSupportToolsURL = _CcvpSupportToolsURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 1, 9),
    _CcvpSupportToolsURL_Type()
)
ccvpSupportToolsURL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSupportToolsURL.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSupportToolsURL.setDescription("The support tools URL object holds the URL for an enterprise contact center support tools application server. The support tools application server is an optional component of the solution and offers a centralized server for diagnostic and troubleshooting tools. This object offers a navigation point from the management station (assuming a web interface) to quickly access the support tools application server.")
_CcvpEnableNotifications_Type = TruthValue
_CcvpEnableNotifications_Object = MibScalar
ccvpEnableNotifications = _CcvpEnableNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 1, 10),
    _CcvpEnableNotifications_Type()
)
ccvpEnableNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpEnableNotifications.setStatus("current")
if mibBuilder.loadTexts:
    ccvpEnableNotifications.setDescription("The enable notifications object allows the management station to disable and alternatively enable outbound notifications. By default, notifications are enabled.")
_CcvpLicensingInfo_ObjectIdentity = ObjectIdentity
ccvpLicensingInfo = _CcvpLicensingInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2)
)
_CcvpLicRtPortsAvail_Type = Gauge32
_CcvpLicRtPortsAvail_Object = MibScalar
ccvpLicRtPortsAvail = _CcvpLicRtPortsAvail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 1),
    _CcvpLicRtPortsAvail_Type()
)
ccvpLicRtPortsAvail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicRtPortsAvail.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicRtPortsAvail.setUnits("ports")
if mibBuilder.loadTexts:
    ccvpLicRtPortsAvail.setDescription("The real-time port licenses available object is a real-time snapshot metric indicating the number of port licenses available for the processing of new calls. Exactly one port license is used per call, independent of the calls traversal of the individual call server subsystems.")
_CcvpLicRtPortsInUse_Type = Gauge32
_CcvpLicRtPortsInUse_Object = MibScalar
ccvpLicRtPortsInUse = _CcvpLicRtPortsInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 2),
    _CcvpLicRtPortsInUse_Type()
)
ccvpLicRtPortsInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicRtPortsInUse.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicRtPortsInUse.setUnits("ports")
if mibBuilder.loadTexts:
    ccvpLicRtPortsInUse.setDescription("The real-time ports in use object is a real-time snapshot metric indicating the number of port licenses currently in use on the call server. Exactly one port license is used per call, independent of the call's traversal of the individual call server subsystems.")


class _CcvpLicRtPortState_Type(Integer32):
    """Custom type ccvpLicRtPortState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("safe", 0),
          ("unknown", 1),
          ("warning", 2),
          ("critical", 3),
          ("failure", 4))
    )


_CcvpLicRtPortState_Type.__name__ = "Integer32"
_CcvpLicRtPortState_Object = MibScalar
ccvpLicRtPortState = _CcvpLicRtPortState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 3),
    _CcvpLicRtPortState_Type()
)
ccvpLicRtPortState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicRtPortState.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicRtPortState.setDescription("The real-time port state object is a real-time snapshot metric indicating the threshold level of port license usage. There are five levels: 'safe' Port usage is within a safe range. 'unknown' Port usage state is currently unknown. 'warning' Port usage is rising, approaching a level of concern. 'critical' Port usage is precariously close to the limit. 'failure' Port usage has reached or exceeded the maximum allowable and calls are currently being rejected. An administrator may set the required percentage of port licenses in use needed to reach a given threshold level, with the exception of the failure level which is reached when the number of ports checked out is equal to the total number of licenses ports.")
_CcvpLicIntLastUpdate_Type = DateAndTime
_CcvpLicIntLastUpdate_Object = MibScalar
ccvpLicIntLastUpdate = _CcvpLicIntLastUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 4),
    _CcvpLicIntLastUpdate_Type()
)
ccvpLicIntLastUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicIntLastUpdate.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicIntLastUpdate.setDescription("The interval last update object holds the date and time of the last refresh of interval and aggregate statistic object values. Interval and aggregate statistics are reported at a regular interval (the interval held by the interval period object).")


class _CcvpLicIntPeriod_Type(Gauge32):
    """Custom type ccvpLicIntPeriod based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1440),
    )


_CcvpLicIntPeriod_Type.__name__ = "Gauge32"
_CcvpLicIntPeriod_Object = MibScalar
ccvpLicIntPeriod = _CcvpLicIntPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 5),
    _CcvpLicIntPeriod_Type()
)
ccvpLicIntPeriod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicIntPeriod.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicIntPeriod.setUnits("minutes")
if mibBuilder.loadTexts:
    ccvpLicIntPeriod.setDescription("The interval period object defines the number of minutes of accumulated values for the 'interval' and 'aggregate' statistic objects in this instrumentation group. Once this period elapses, each CVP service reports the next group of accumulated interval and aggregate statistical values.")
_CcvpLicIntPortReqs_Type = Gauge32
_CcvpLicIntPortReqs_Object = MibScalar
ccvpLicIntPortReqs = _CcvpLicIntPortReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 6),
    _CcvpLicIntPortReqs_Type()
)
ccvpLicIntPortReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicIntPortReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicIntPortReqs.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpLicIntPortReqs.setDescription("The interval port requests object is an interval metric indicating the number of port license checkout requests made in the current interval. For each port license checkout request, whether it checks out a new port license or not, this object value is increased by one.")
_CcvpLicIntAvgPortReqs_Type = Gauge32
_CcvpLicIntAvgPortReqs_Object = MibScalar
ccvpLicIntAvgPortReqs = _CcvpLicIntAvgPortReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 7),
    _CcvpLicIntAvgPortReqs_Type()
)
ccvpLicIntAvgPortReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicIntAvgPortReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicIntAvgPortReqs.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpLicIntAvgPortReqs.setDescription("The interval average port requests per minute object is an interval metric indicating the average number of port license checkout requests made per minute in the current interval. This metric is calculated by dividing the port license requests metric by the number of minutes elapsed in the current interval.")
_CcvpLicIntMaxPortsInUse_Type = Gauge32
_CcvpLicIntMaxPortsInUse_Object = MibScalar
ccvpLicIntMaxPortsInUse = _CcvpLicIntMaxPortsInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 8),
    _CcvpLicIntMaxPortsInUse_Type()
)
ccvpLicIntMaxPortsInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicIntMaxPortsInUse.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicIntMaxPortsInUse.setUnits("ports")
if mibBuilder.loadTexts:
    ccvpLicIntMaxPortsInUse.setDescription("The interval maximum ports in use object is an interval metric indicating the peak number of simultaneous port licenses used during this interval. When a port checkout occurs, this object value is set to the current port licenses in use object value if that value is greater than this object's current peak value.")
_CcvpLicIntPortReqsDenied_Type = Gauge32
_CcvpLicIntPortReqsDenied_Object = MibScalar
ccvpLicIntPortReqsDenied = _CcvpLicIntPortReqsDenied_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 9),
    _CcvpLicIntPortReqsDenied_Type()
)
ccvpLicIntPortReqsDenied.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicIntPortReqsDenied.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicIntPortReqsDenied.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpLicIntPortReqsDenied.setDescription("The interval port requests denied object is an interval metric indicating the number of port license checkout requests that were denied during this interval. The only reason a port license checkout request would be denied is if the number of port licenses checked out at the time of the request is equal to the total number of port license available. When a port license checkout is denied, the call does not receive regular treatment (caller may hear a busy tone or an error message).")
_CcvpLicAggPortReqs_Type = Counter64
_CcvpLicAggPortReqs_Object = MibScalar
ccvpLicAggPortReqs = _CcvpLicAggPortReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 10),
    _CcvpLicAggPortReqs_Type()
)
ccvpLicAggPortReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicAggPortReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicAggPortReqs.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpLicAggPortReqs.setDescription("The aggregate port requests object is an aggregate metric indicating the number of port license checkout requests made since the system was started. For each port license checkout request, whether it checks out new port license or not, this object value is increased by one.")
_CcvpLicAggAvgPortReqs_Type = Counter64
_CcvpLicAggAvgPortReqs_Object = MibScalar
ccvpLicAggAvgPortReqs = _CcvpLicAggAvgPortReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 11),
    _CcvpLicAggAvgPortReqs_Type()
)
ccvpLicAggAvgPortReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicAggAvgPortReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicAggAvgPortReqs.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpLicAggAvgPortReqs.setDescription("The aggregate average port requests per minute object is an aggregate metric indicating the average number of port license checkout requests made per minute since the system was started. This object value is calculated by dividing the aggregate port license requests metric by the number of minutes elapsed since the system was started.")
_CcvpLicAggMaxPortsInUse_Type = Counter64
_CcvpLicAggMaxPortsInUse_Object = MibScalar
ccvpLicAggMaxPortsInUse = _CcvpLicAggMaxPortsInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 12),
    _CcvpLicAggMaxPortsInUse_Type()
)
ccvpLicAggMaxPortsInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicAggMaxPortsInUse.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicAggMaxPortsInUse.setUnits("ports")
if mibBuilder.loadTexts:
    ccvpLicAggMaxPortsInUse.setDescription("The aggregate maximum ports in use object is an aggregate metric indicating the peak number of simultaneous port licenses used since the start of the system. When a port checkout occurs, this object value is set to the current port licenses in use object value if that value is greater than this object's current peak value.")
_CcvpLicAggPortReqsDenied_Type = Counter64
_CcvpLicAggPortReqsDenied_Object = MibScalar
ccvpLicAggPortReqsDenied = _CcvpLicAggPortReqsDenied_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 13),
    _CcvpLicAggPortReqsDenied_Type()
)
ccvpLicAggPortReqsDenied.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicAggPortReqsDenied.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicAggPortReqsDenied.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpLicAggPortReqsDenied.setDescription("The aggregate port requests denied object is an aggregate metric indicating the number of port license checkout requests that were denied since the start of the system. The only reason a port license checkout request would be denied is if the number of port licenses checked out at the time of the request is equal to the total number of port licenses available. When a port license checkout is denied, the call does not receive regular treatment (the caller may hear a busy tone or an error message).")


class _CcvpLicPortUsageWarning_Type(Gauge32):
    """Custom type ccvpLicPortUsageWarning based on Gauge32"""
    defaultValue = 94


_CcvpLicPortUsageWarning_Type.__name__ = "Gauge32"
_CcvpLicPortUsageWarning_Object = MibScalar
ccvpLicPortUsageWarning = _CcvpLicPortUsageWarning_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 14),
    _CcvpLicPortUsageWarning_Type()
)
ccvpLicPortUsageWarning.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicPortUsageWarning.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicPortUsageWarning.setUnits("percent")
if mibBuilder.loadTexts:
    ccvpLicPortUsageWarning.setDescription("The port usage warning object reflects the threshold value of a port usage state transition from 'safe' to 'warning'. The threshold is represented as a percentage of ports currently in use. When the percentage of ports used -- ports in use divided by port available (the maximum permitted with this license) -- meets or exceeds this threshold value, there is concern that the system may soon exhaust all available ports.")


class _CcvpLicPortUsageCritical_Type(Gauge32):
    """Custom type ccvpLicPortUsageCritical based on Gauge32"""
    defaultValue = 97


_CcvpLicPortUsageCritical_Type.__name__ = "Gauge32"
_CcvpLicPortUsageCritical_Object = MibScalar
ccvpLicPortUsageCritical = _CcvpLicPortUsageCritical_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 2, 15),
    _CcvpLicPortUsageCritical_Type()
)
ccvpLicPortUsageCritical.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpLicPortUsageCritical.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicPortUsageCritical.setUnits("percent")
if mibBuilder.loadTexts:
    ccvpLicPortUsageCritical.setDescription("The port usage critical object reflects the threshold value of a port usage state transition from 'warning' to 'critical'. The threshold is represented as a percentage of ports currently in use. When the percentage of ports used -- ports in use divided by port available (the maximum permitted with this license) -- meets or exceeds this threshold value, there is concern that the system will soon exhaust all available ports.")
_CcvpThreadPoolInfo_ObjectIdentity = ObjectIdentity
ccvpThreadPoolInfo = _CcvpThreadPoolInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 3)
)
_CcvpTPoolRtIdleThreads_Type = Gauge32
_CcvpTPoolRtIdleThreads_Object = MibScalar
ccvpTPoolRtIdleThreads = _CcvpTPoolRtIdleThreads_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 3, 1),
    _CcvpTPoolRtIdleThreads_Type()
)
ccvpTPoolRtIdleThreads.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpTPoolRtIdleThreads.setStatus("current")
if mibBuilder.loadTexts:
    ccvpTPoolRtIdleThreads.setUnits("threads")
if mibBuilder.loadTexts:
    ccvpTPoolRtIdleThreads.setDescription("The real-time idle threads object is a real-time snapshot metric indicating the number of idle threads in the pool waiting for work. The thread pool is a cache of threads used (by CVP components only) for the processing of relatively short tasks. Using a thread pool eliminates the waste of resources encountered when rapidly creating and destroying threads for these types of tasks.")
_CcvpTPoolRtRunningThreads_Type = Gauge32
_CcvpTPoolRtRunningThreads_Object = MibScalar
ccvpTPoolRtRunningThreads = _CcvpTPoolRtRunningThreads_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 3, 2),
    _CcvpTPoolRtRunningThreads_Type()
)
ccvpTPoolRtRunningThreads.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpTPoolRtRunningThreads.setStatus("current")
if mibBuilder.loadTexts:
    ccvpTPoolRtRunningThreads.setUnits("threads")
if mibBuilder.loadTexts:
    ccvpTPoolRtRunningThreads.setDescription("The real-time running threads object is a real-time snapshot metric indicating the number of running threads in the pool currently processing work. The thread pool is a cache of threads used (by CVP components only) for the processing of relatively short tasks. Using a thread pool eliminates the waste of resources encountered when rapidly creating and destroying threads for these types of tasks.")
_CcvpTPoolRtCoreThreads_Type = Gauge32
_CcvpTPoolRtCoreThreads_Object = MibScalar
ccvpTPoolRtCoreThreads = _CcvpTPoolRtCoreThreads_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 3, 3),
    _CcvpTPoolRtCoreThreads_Type()
)
ccvpTPoolRtCoreThreads.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpTPoolRtCoreThreads.setStatus("current")
if mibBuilder.loadTexts:
    ccvpTPoolRtCoreThreads.setUnits("threads")
if mibBuilder.loadTexts:
    ccvpTPoolRtCoreThreads.setDescription("The real-time core threads object is a real-time snapshot metric indicating the number of threads in the pool that will never be destroyed no matter how long they remain idle. The thread pool is a cache of threads used (by CVP components only) for the processing of relatively short tasks. Using a thread pool eliminates the waste of resources encountered when rapidly creating and destroying threads for these types of tasks.")
_CcvpTPoolRtMaxThreadsAvail_Type = Gauge32
_CcvpTPoolRtMaxThreadsAvail_Object = MibScalar
ccvpTPoolRtMaxThreadsAvail = _CcvpTPoolRtMaxThreadsAvail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 3, 4),
    _CcvpTPoolRtMaxThreadsAvail_Type()
)
ccvpTPoolRtMaxThreadsAvail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpTPoolRtMaxThreadsAvail.setStatus("current")
if mibBuilder.loadTexts:
    ccvpTPoolRtMaxThreadsAvail.setUnits("threads")
if mibBuilder.loadTexts:
    ccvpTPoolRtMaxThreadsAvail.setDescription("Thereal-time maximum threads available object is a real-time snapshot metric indicating the maximum number of threads in the pool that can exist simultaneously. The thread pool is a cache of threads used (by CVP components only) for the processing of relatively short tasks. Using a thread pool eliminates the waste of resources encountered when rapidly creating and destroying threads for these types of tasks.")
_CcvpTPoolRtMaxThreadsUsed_Type = Gauge32
_CcvpTPoolRtMaxThreadsUsed_Object = MibScalar
ccvpTPoolRtMaxThreadsUsed = _CcvpTPoolRtMaxThreadsUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 3, 5),
    _CcvpTPoolRtMaxThreadsUsed_Type()
)
ccvpTPoolRtMaxThreadsUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpTPoolRtMaxThreadsUsed.setStatus("current")
if mibBuilder.loadTexts:
    ccvpTPoolRtMaxThreadsUsed.setUnits("threads")
if mibBuilder.loadTexts:
    ccvpTPoolRtMaxThreadsUsed.setDescription("The real-time maximum threads used object is a real-time snapshot metric indicating the peak number of threads in the pool that are simultaneously tasked with work to process. The thread pool is a cache of threads used (by CVP components only) for the processing of relatively short tasks. Using a thread pool eliminates the waste of resources encountered when rapidly creating and destroying threads for these types of tasks.")
_CcvpJvmInfo_ObjectIdentity = ObjectIdentity
ccvpJvmInfo = _CcvpJvmInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 4)
)
_CcvpJvmRtMaxMemUsed_Type = Gauge32
_CcvpJvmRtMaxMemUsed_Object = MibScalar
ccvpJvmRtMaxMemUsed = _CcvpJvmRtMaxMemUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 4, 1),
    _CcvpJvmRtMaxMemUsed_Type()
)
ccvpJvmRtMaxMemUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpJvmRtMaxMemUsed.setStatus("current")
if mibBuilder.loadTexts:
    ccvpJvmRtMaxMemUsed.setUnits("bytes")
if mibBuilder.loadTexts:
    ccvpJvmRtMaxMemUsed.setDescription("The real-time maximum memory used object is a real-time snapshot metric indicating the peak memory usage by the Java virtual machine since startup. The object value is expressed as a count of bytes and indicates the high water mark of memory used simultaneously by this JVM.")
_CcvpJvmRtCurrMemUsed_Type = Gauge32
_CcvpJvmRtCurrMemUsed_Object = MibScalar
ccvpJvmRtCurrMemUsed = _CcvpJvmRtCurrMemUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 4, 2),
    _CcvpJvmRtCurrMemUsed_Type()
)
ccvpJvmRtCurrMemUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpJvmRtCurrMemUsed.setStatus("current")
if mibBuilder.loadTexts:
    ccvpJvmRtCurrMemUsed.setUnits("bytes")
if mibBuilder.loadTexts:
    ccvpJvmRtCurrMemUsed.setDescription("The real-time current memory used object is a real-time snapshot metric indicating the current memory usage by the Java virtual machine. The object value is expressed as a count of bytes and indicates the current amount of memory used by this JVM.")
_CcvpJvmRtMaxMemAvail_Type = Gauge32
_CcvpJvmRtMaxMemAvail_Object = MibScalar
ccvpJvmRtMaxMemAvail = _CcvpJvmRtMaxMemAvail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 4, 3),
    _CcvpJvmRtMaxMemAvail_Type()
)
ccvpJvmRtMaxMemAvail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpJvmRtMaxMemAvail.setStatus("current")
if mibBuilder.loadTexts:
    ccvpJvmRtMaxMemAvail.setUnits("bytes")
if mibBuilder.loadTexts:
    ccvpJvmRtMaxMemAvail.setDescription("The real-time maximum memory available object is a real-time snapshot metric indicating the amount of memory available to the Java virtual machine. The object value is expresses as a count of bytes and indicates the amount of system memory available for use by the JVM.")
_CcvpJvmRtCurrMemAvail_Type = Gauge32
_CcvpJvmRtCurrMemAvail_Object = MibScalar
ccvpJvmRtCurrMemAvail = _CcvpJvmRtCurrMemAvail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 4, 4),
    _CcvpJvmRtCurrMemAvail_Type()
)
ccvpJvmRtCurrMemAvail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpJvmRtCurrMemAvail.setStatus("current")
if mibBuilder.loadTexts:
    ccvpJvmRtCurrMemAvail.setUnits("bytes")
if mibBuilder.loadTexts:
    ccvpJvmRtCurrMemAvail.setDescription("The real-time current memory available object is a real-time snapshot metric indicating the amount of avilable memory in the Java virtual machine. The object value is expressed as a count of bytes and indicates the amount of current system memory claimed by the JVM that is not currently being used.")
_CcvpJvmRtCurrThreadsInUse_Type = Gauge32
_CcvpJvmRtCurrThreadsInUse_Object = MibScalar
ccvpJvmRtCurrThreadsInUse = _CcvpJvmRtCurrThreadsInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 4, 5),
    _CcvpJvmRtCurrThreadsInUse_Type()
)
ccvpJvmRtCurrThreadsInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpJvmRtCurrThreadsInUse.setStatus("current")
if mibBuilder.loadTexts:
    ccvpJvmRtCurrThreadsInUse.setUnits("threads")
if mibBuilder.loadTexts:
    ccvpJvmRtCurrThreadsInUse.setDescription("The real-time current threads in use object is a real-time snapshot metric indicating a count of threads that are in use in the Java virtual machine. The number of threads in use by the JVM include all of the CVP standalone and thread pool threads as well as those threads created by the web application server running within the same JVM.")
_CcvpJvmRtMaxThreadsUsed_Type = Gauge32
_CcvpJvmRtMaxThreadsUsed_Object = MibScalar
ccvpJvmRtMaxThreadsUsed = _CcvpJvmRtMaxThreadsUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 4, 6),
    _CcvpJvmRtMaxThreadsUsed_Type()
)
ccvpJvmRtMaxThreadsUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpJvmRtMaxThreadsUsed.setStatus("current")
if mibBuilder.loadTexts:
    ccvpJvmRtMaxThreadsUsed.setUnits("threads")
if mibBuilder.loadTexts:
    ccvpJvmRtMaxThreadsUsed.setDescription("The real-time maximum threads used object is a real-time snapshot metric indicating the peak amount of threads used simultaneously in the Java virtual machine since startup. The maximum number of threads used by the JVM includes all Customer Voice Portal standalone and thread pool threads as well as threads created by the web application server running within the same JVM.")
_CcvpJvmRtUpTime_Type = Counter64
_CcvpJvmRtUpTime_Object = MibScalar
ccvpJvmRtUpTime = _CcvpJvmRtUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 4, 7),
    _CcvpJvmRtUpTime_Type()
)
ccvpJvmRtUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpJvmRtUpTime.setStatus("current")
if mibBuilder.loadTexts:
    ccvpJvmRtUpTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccvpJvmRtUpTime.setDescription("The real-time up time object is a real-time snapshot metric indicating how long the JVM has been running. The object value is expressed as a count of milliseconds that have elapsed since the Java virual machine process began executing.")
_CcvpServices_ObjectIdentity = ObjectIdentity
ccvpServices = _CcvpServices_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 5)
)
_CcvpServiceTable_Object = MibTable
ccvpServiceTable = _CcvpServiceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 5, 1)
)
if mibBuilder.loadTexts:
    ccvpServiceTable.setStatus("current")
if mibBuilder.loadTexts:
    ccvpServiceTable.setDescription("The service table is a list of Customer Voice Portal (CVP) functional services. A CVP solution includes a collection of interconnected functional services, each of which perform a specific, necessary function of the CVP application. This table enumerates and lists all CVP functional services installed and configured on this server. A single server is permitted to have multiple functional services of a different type, but also multiple services of the same type (although far less likely). The service table is indexed by a unique numeric identifier for each functional service. This service index is arbitrarily assigned by the SNMP agent. These same index values are used in the individual service information tables, thus, the individual service information tables have a sparse dependency relationship with this table. The SNMP agent constructs the service table at startup based upon static data saved in a properties file. Since services can only be configured while the CVP application is stopped, service table entries cannot be added to or deleted from the table at run time. Object values can and will be modified by the agent but not the management station. All objects in this table are read-only to the management station.")
_CcvpServiceEntry_Object = MibTableRow
ccvpServiceEntry = _CcvpServiceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 5, 1, 1)
)
ccvpServiceEntry.setIndexNames(
    (0, "CISCO-CVP-MIB", "ccvpServiceIndex"),
)
if mibBuilder.loadTexts:
    ccvpServiceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccvpServiceEntry.setDescription("Each service entry represents a Customer Voice Portal functional service installed and configured on this server. This table lists these functional services and provides a map to the service information table entry via the index.")
_CcvpServiceIndex_Type = CcvpIndex
_CcvpServiceIndex_Object = MibTableColumn
ccvpServiceIndex = _CcvpServiceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 5, 1, 1, 1),
    _CcvpServiceIndex_Type()
)
ccvpServiceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccvpServiceIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccvpServiceIndex.setDescription("The service index is a value that uniquely identifies an entry in the service table. This value is arbitrarily assigned by the SNMP agent.")
_CcvpServiceType_Type = CcvpServiceType
_CcvpServiceType_Object = MibTableColumn
ccvpServiceType = _CcvpServiceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 5, 1, 1, 2),
    _CcvpServiceType_Type()
)
ccvpServiceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpServiceType.setStatus("current")
if mibBuilder.loadTexts:
    ccvpServiceType.setDescription("The service type object identifies the type of Customer Voice Portal application functional service.")
_CcvpServiceName_Type = SnmpAdminString
_CcvpServiceName_Object = MibTableColumn
ccvpServiceName = _CcvpServiceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 5, 1, 1, 3),
    _CcvpServiceName_Type()
)
ccvpServiceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpServiceName.setStatus("current")
if mibBuilder.loadTexts:
    ccvpServiceName.setDescription("The service name object is a user-intuitive textual name for the Customer Voice Portal application service.")
_CcvpServiceStatus_Type = CcvpServiceStatus
_CcvpServiceStatus_Object = MibTableColumn
ccvpServiceStatus = _CcvpServiceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 5, 1, 1, 4),
    _CcvpServiceStatus_Type()
)
ccvpServiceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpServiceStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccvpServiceStatus.setDescription("The service status object is the last known status of the Customer Voice Portal application service.")
_CcvpServiceIntLastUpdate_Type = DateAndTime
_CcvpServiceIntLastUpdate_Object = MibTableColumn
ccvpServiceIntLastUpdate = _CcvpServiceIntLastUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 5, 1, 1, 5),
    _CcvpServiceIntLastUpdate_Type()
)
ccvpServiceIntLastUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpServiceIntLastUpdate.setStatus("current")
if mibBuilder.loadTexts:
    ccvpServiceIntLastUpdate.setDescription("The service interval last update object holds the date and time of the last refresh of interval and aggregate statistic object values for this CVP service. Interval and aggregate statistics are reported at a regular interval (the interval held by the interval period object).")
_CcvpServiceIntPeriod_Type = Gauge32
_CcvpServiceIntPeriod_Object = MibTableColumn
ccvpServiceIntPeriod = _CcvpServiceIntPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 5, 1, 1, 6),
    _CcvpServiceIntPeriod_Type()
)
ccvpServiceIntPeriod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpServiceIntPeriod.setStatus("current")
if mibBuilder.loadTexts:
    ccvpServiceIntPeriod.setDescription("The interval period object defines the number of minutes of accumulated values for the 'interval' and 'aggregate' statistic objects in this instrumentation group. Once this period elapses, each CVP service reports the next group of accumulated interval and aggregate statistical values.")
_CcvpServiceInfo_ObjectIdentity = ObjectIdentity
ccvpServiceInfo = _CcvpServiceInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6)
)
_CcvpSipTable_Object = MibTable
ccvpSipTable = _CcvpSipTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1)
)
if mibBuilder.loadTexts:
    ccvpSipTable.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipTable.setDescription("The SIP service table lists each Customer Voice Portal SIP service configured on this server. The CVP SIP service is a software module which always resides in the CVP Call Server. The CVP SIP service is a SIP Back-to-Back User Agent (B2BUA). On the front end, it supports two SIP call legs, one incoming and one outgoing. This service does not terminate RTP flows; it only deals with SIP messages. On the back end, the SIP service implements the (GED-125) Service Control Interface (SCI) to the Cisco Intelligent Contact Management (ICM) application for call control functions only (no VRU scripts). The purpose of a B2BUA is to act as an active intermediary for a call, communicating with both the source and the destination legs of the call, and providing 3rd party call control capabilities on behalf of a routing engine (such as the ICM contact router). Because it must track the call throughout its life, it becomes a key source of call-level reporting data and a natural place for moderating call switching resources. Generally speaking, a SIP B2BUA is two User Agents (UAs). The device receives incoming calls in one UA and immediately creates an outgoing call via its other UA. Thereafter, all SIP messages from either one are forwarded to the other. What makes it useful is the fact that it puts ICM in between the two legs. On incoming calls, it asks the ICM where the outgoing call should be addressed. Once the call has been delivered, ICM has the opportunity to end the outgoing leg and reconnect it to a subsequent destination. In practice, there will typically be a delivery to the subsequent agents (call center agents - a human resources tasked with answering inbound calls and providing specific services) or back to the VRU leg. The SIP service table has a sparse dependent relationship with the (generic) ccvpService table. The service index acts as the primary index, relating the entry to the corresponding entry in the ccvpService table. The SNMP agent constructs this table at startup. Since services can only be added or deleted when the CVP application is stopped, service information entries cannot be added to or deleted from the table either by the agent or the management station while the application is running. The agent will update service information table objects as their values change when the application is running. All objects in this table are read-only to the management station.")
_CcvpSipEntry_Object = MibTableRow
ccvpSipEntry = _CcvpSipEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1)
)
ccvpSipEntry.setIndexNames(
    (0, "CISCO-CVP-MIB", "ccvpServiceIndex"),
)
if mibBuilder.loadTexts:
    ccvpSipEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipEntry.setDescription("Each entry represents a Customer Voice Portal (CVP) SIP service configured on the server. The SIP service acts as an active intermediary for a call, communicating with both the source and destination legs of the call, and providing 3rd party call control capabilities on behalf of a routing engine.")
_CcvpSipRtActiveCalls_Type = Gauge32
_CcvpSipRtActiveCalls_Object = MibTableColumn
ccvpSipRtActiveCalls = _CcvpSipRtActiveCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 1),
    _CcvpSipRtActiveCalls_Type()
)
ccvpSipRtActiveCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipRtActiveCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipRtActiveCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpSipRtActiveCalls.setDescription("The real-time active calls object is a real-time snapshot metric indicating a count of active calls being handled by the CVP SIP service. It will not include H323 calls.")
_CcvpSipRtTotalCallLegs_Type = Gauge32
_CcvpSipRtTotalCallLegs_Object = MibTableColumn
ccvpSipRtTotalCallLegs = _CcvpSipRtTotalCallLegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 2),
    _CcvpSipRtTotalCallLegs_Type()
)
ccvpSipRtTotalCallLegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipRtTotalCallLegs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipRtTotalCallLegs.setUnits("call legs")
if mibBuilder.loadTexts:
    ccvpSipRtTotalCallLegs.setDescription("The real-time total call legs object is a real-time snapshot metric indicating a count of the number of SIP call legs being handled by the SIP service. A call leg is also known as a SIP dialog. The object value includes incoming, outgoing and ringtone type call legs. For each active call in the SIP subsystem, there will be an incoming call leg and an outgoing call leg to the destination of the transfer label.")
_CcvpSipIntNewCalls_Type = Gauge32
_CcvpSipIntNewCalls_Object = MibTableColumn
ccvpSipIntNewCalls = _CcvpSipIntNewCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 3),
    _CcvpSipIntNewCalls_Type()
)
ccvpSipIntNewCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipIntNewCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipIntNewCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpSipIntNewCalls.setDescription("The interval new calls object is a metric indicating the number of SIP INVITE messages received by CVP since system start time. The object value also includes failed calls as well as calls rejected due to the SIP service being in an 'out of service' state.")
_CcvpSipIntConnectsRcv_Type = Gauge32
_CcvpSipIntConnectsRcv_Object = MibTableColumn
ccvpSipIntConnectsRcv = _CcvpSipIntConnectsRcv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 4),
    _CcvpSipIntConnectsRcv_Type()
)
ccvpSipIntConnectsRcv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipIntConnectsRcv.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipIntConnectsRcv.setUnits("connects")
if mibBuilder.loadTexts:
    ccvpSipIntConnectsRcv.setDescription("The interval connects received object is a metric indicating the number of CONNECT messages received by the SIP service in order to perform a Customer Voice Portal transfer, since system start. The object value also includes the regular CVP transfers as well as 'Refer' transfers. Any label coming from the ICM service is considered a CONNECT message, whether it is a label to send to the VRU or a label to transfer to an agent.")
_CcvpSipIntAvgLatency1_Type = Gauge32
_CcvpSipIntAvgLatency1_Object = MibTableColumn
ccvpSipIntAvgLatency1 = _CcvpSipIntAvgLatency1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 5),
    _CcvpSipIntAvgLatency1_Type()
)
ccvpSipIntAvgLatency1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipIntAvgLatency1.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipIntAvgLatency1.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccvpSipIntAvgLatency1.setDescription("The interval average latency first object is a metric indicating the average period of time elapsed between the arrival of a CONNECT message from ICM and when the call is actually answered, on the first transfer request for the calls. The object value also includes the average latency computation for all the calls that have been answered on the first transfer since system start. The first transfer in comprehensive deployments is typically to the VXML gateway, which will answer quickly. In call director deployments, the first transfer may be to an agent or to another SIP endpoint in the network, such as an automatic call distributor (ACD). This object value calculation does not include latency for REFER transfers.")
_CcvpSipIntAvgLatency2_Type = Gauge32
_CcvpSipIntAvgLatency2_Object = MibTableColumn
ccvpSipIntAvgLatency2 = _CcvpSipIntAvgLatency2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 6),
    _CcvpSipIntAvgLatency2_Type()
)
ccvpSipIntAvgLatency2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipIntAvgLatency2.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipIntAvgLatency2.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccvpSipIntAvgLatency2.setDescription("The interval average latency second object is a metric indicating the average period of time between the arrival of a CONNECT message from ICM and when the call is actually answered, on the second and subsequent transfer request for the call. The object value reflects the average latency computation for all of the calls that have been answered on the second and any subsequent transfers since system start. The second transfer in comprehensive deployments is typically to the agent on the Call Manager, and will indicate the average time to answer for agents. The computation for this metric does not include intermediate calls to play ringback for callers during subsequent Customer Voice Portal transfers. This object value calculation does not include latency for REFER transfers.")
_CcvpSipIntFailedXferPre_Type = Gauge32
_CcvpSipIntFailedXferPre_Object = MibTableColumn
ccvpSipIntFailedXferPre = _CcvpSipIntFailedXferPre_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 7),
    _CcvpSipIntFailedXferPre_Type()
)
ccvpSipIntFailedXferPre.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipIntFailedXferPre.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipIntFailedXferPre.setUnits("transfers")
if mibBuilder.loadTexts:
    ccvpSipIntFailedXferPre.setDescription("The interval failed transfers pre-dialog object is a metric indicating the total number of failed transfers on the first Customer Voice Portal transfer since system start. A SIP dialog is established after the first CVP transfer is completed. The object value does not include rejections due to the SIP service being in an 'out of service' state. The object value does include failed transfers that were attempted after a label was returned from the ICM within the CONNECT message body.")
_CcvpSipIntFailedXferPost_Type = Gauge32
_CcvpSipIntFailedXferPost_Object = MibTableColumn
ccvpSipIntFailedXferPost = _CcvpSipIntFailedXferPost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 8),
    _CcvpSipIntFailedXferPost_Type()
)
ccvpSipIntFailedXferPost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipIntFailedXferPost.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipIntFailedXferPost.setUnits("transfers")
if mibBuilder.loadTexts:
    ccvpSipIntFailedXferPost.setDescription("The interval failed transfers post-dialog object is a metric indicating the total number of failed transfers on second and subsequent Customer Voice Portal transfers since system start. After a SIP dialog is established, CVP performs SIP transfers using re-INVITE messages. The object value does not include rejections of SIP REFER transfers. The object value does include failed transfers that were attempted after a label was returned from the ICM within the CONNECT message body.")
_CcvpSipAggNewCalls_Type = Counter64
_CcvpSipAggNewCalls_Object = MibTableColumn
ccvpSipAggNewCalls = _CcvpSipAggNewCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 9),
    _CcvpSipAggNewCalls_Type()
)
ccvpSipAggNewCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipAggNewCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipAggNewCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpSipAggNewCalls.setDescription("The aggregate new calls object is a metric indicating the number of SIP INVITE messages received by the Customer Voice Portal application since service start. The object value includes failed calls as well as calls rejected due to the SIP service being in an 'out of service' state.")
_CcvpSipAggConnectsRcv_Type = Counter64
_CcvpSipAggConnectsRcv_Object = MibTableColumn
ccvpSipAggConnectsRcv = _CcvpSipAggConnectsRcv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 10),
    _CcvpSipAggConnectsRcv_Type()
)
ccvpSipAggConnectsRcv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipAggConnectsRcv.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipAggConnectsRcv.setUnits("connects")
if mibBuilder.loadTexts:
    ccvpSipAggConnectsRcv.setDescription("The aggregate connects received object is a metric indicating the number of SIP CONNECT messages received by the SIP service in order to perform a Customer Voice Portal transfer, since service start. This object value includes regular CVP transfers as well as REFER transfers. Any label coming from the ICM service is considered to be a CONNECT message, whether it is a label to send the call to the VRU or a label to transfer the call to an agent.")
_CcvpSipAggAvgLatency1_Type = Gauge32
_CcvpSipAggAvgLatency1_Object = MibTableColumn
ccvpSipAggAvgLatency1 = _CcvpSipAggAvgLatency1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 11),
    _CcvpSipAggAvgLatency1_Type()
)
ccvpSipAggAvgLatency1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipAggAvgLatency1.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipAggAvgLatency1.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccvpSipAggAvgLatency1.setDescription("The aggregate average latency first (transfer) object is a metric indicating the average period of time elapsed between receipt of the CONNECT message from the ICM and the moment when the call is actually answered, on the first transfer request for the calls. The object value is the computed average latency, since service start, for all calls that have been answered on the first transfer. The first transfer in comprehensive deployments is typically to the VXML gateway, which will answer quickly. In call director deployments, the first transfer may be to an agent or another SIP endpoint in the network, such as an automatic call distributor (ACD). The object value computation does not include REFER transfer latency.")
_CcvpSipAggAvgLatency2_Type = Gauge32
_CcvpSipAggAvgLatency2_Object = MibTableColumn
ccvpSipAggAvgLatency2 = _CcvpSipAggAvgLatency2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 12),
    _CcvpSipAggAvgLatency2_Type()
)
ccvpSipAggAvgLatency2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipAggAvgLatency2.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipAggAvgLatency2.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccvpSipAggAvgLatency2.setDescription("The aggregate average latency second (transfer) object is a metric indicating the average period of time elapsed between receipt of the CONNECT message from the ICM and the moment when the call is actually answered, on the second and subsequent transfer requests for the calls. The object value is the computed average latency, since service start, for all calls that have been answered on the second or subsequent transfers. The second transfer in comprehensive deployments is typically to the agent on the Call Manager, and will indicate the average time to answer for agents. The computed object value does not include intermediate calls to play ringback for callers during subsequent CVP transfers. The object value computation does not include REFER transfer latency.")
_CcvpSipAggFailedXferPre_Type = Counter64
_CcvpSipAggFailedXferPre_Object = MibTableColumn
ccvpSipAggFailedXferPre = _CcvpSipAggFailedXferPre_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 13),
    _CcvpSipAggFailedXferPre_Type()
)
ccvpSipAggFailedXferPre.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipAggFailedXferPre.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipAggFailedXferPre.setUnits("transfers")
if mibBuilder.loadTexts:
    ccvpSipAggFailedXferPre.setDescription("The aggregate failed transfers pre-dialog object is a count of failed transfers on the first Customer Voice Portal transfer since service start. A SIP dialog is established after the first CVP transfer is completed. The object value does not include rejections due to the SIP service being in an 'out of service' state. The object value does include failed transfers that were attempted after a label was returned by the ICM within a CONNECT message body.")
_CcvpSipAggFailedXferPost_Type = Counter64
_CcvpSipAggFailedXferPost_Object = MibTableColumn
ccvpSipAggFailedXferPost = _CcvpSipAggFailedXferPost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 14),
    _CcvpSipAggFailedXferPost_Type()
)
ccvpSipAggFailedXferPost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipAggFailedXferPost.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipAggFailedXferPost.setUnits("transfers")
if mibBuilder.loadTexts:
    ccvpSipAggFailedXferPost.setDescription("The aggregate failed transfers post-dialog object is a count of failed transfers on second and subsequent Customer Voice Portal transfers since service start. After SIP dialog is established, CVP performs SIP transfers using re-INVITE messages. The object value does not include rejections of SIP REFER transfers. The object value does include failed transfers that were attempted after a label was returned by the ICM within a CONNECT message body.")
_CcvpSipRtBasicVideoOffered_Type = Gauge32
_CcvpSipRtBasicVideoOffered_Object = MibTableColumn
ccvpSipRtBasicVideoOffered = _CcvpSipRtBasicVideoOffered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 15),
    _CcvpSipRtBasicVideoOffered_Type()
)
ccvpSipRtBasicVideoOffered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipRtBasicVideoOffered.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipRtBasicVideoOffered.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpSipRtBasicVideoOffered.setDescription("The real-time basic video calls object is a real-time snapshot metric indicating a count of active calls being handled by the CVP SIP service that have had video capability offered by the caller. Video capabilites are negotiated by caller and callee in order for two way video to occur on a call.")
_CcvpSipRtBasicVideoAnswered_Type = Gauge32
_CcvpSipRtBasicVideoAnswered_Object = MibTableColumn
ccvpSipRtBasicVideoAnswered = _CcvpSipRtBasicVideoAnswered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 16),
    _CcvpSipRtBasicVideoAnswered_Type()
)
ccvpSipRtBasicVideoAnswered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipRtBasicVideoAnswered.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipRtBasicVideoAnswered.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpSipRtBasicVideoAnswered.setDescription("The real-time basic video calls object is a real-time snapshot metric indicating a count of active calls being handled by the CVP SIP service that was answered by an IVR or Agent capable of handling video services.")
_CcvpSipIntBasicVideoOffered_Type = Gauge32
_CcvpSipIntBasicVideoOffered_Object = MibTableColumn
ccvpSipIntBasicVideoOffered = _CcvpSipIntBasicVideoOffered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 17),
    _CcvpSipIntBasicVideoOffered_Type()
)
ccvpSipIntBasicVideoOffered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipIntBasicVideoOffered.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipIntBasicVideoOffered.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpSipIntBasicVideoOffered.setDescription("The interval basic video calls object is an interval metric indicating a count of active calls being handled by the CVP SIP service that have had video capability offered by the caller. Video capabilites are negotiated by caller and callee in order for two way video to occur on a call. The interval at which this object is updated is defined by ccvpServiceIntPeriod.")
_CcvpSipIntBasicVideoAnswered_Type = Gauge32
_CcvpSipIntBasicVideoAnswered_Object = MibTableColumn
ccvpSipIntBasicVideoAnswered = _CcvpSipIntBasicVideoAnswered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 18),
    _CcvpSipIntBasicVideoAnswered_Type()
)
ccvpSipIntBasicVideoAnswered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipIntBasicVideoAnswered.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipIntBasicVideoAnswered.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpSipIntBasicVideoAnswered.setDescription("The interval basic video calls object is an interval metric indicating a count of active calls being handled by the CVP SIP service that was handled by an IVR or Agent capable of handling video services. The interval at which this object is updated is defined by ccvpServiceIntPeriod.")
_CcvpSipAggBasicVideoOffered_Type = Counter64
_CcvpSipAggBasicVideoOffered_Object = MibTableColumn
ccvpSipAggBasicVideoOffered = _CcvpSipAggBasicVideoOffered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 19),
    _CcvpSipAggBasicVideoOffered_Type()
)
ccvpSipAggBasicVideoOffered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipAggBasicVideoOffered.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipAggBasicVideoOffered.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpSipAggBasicVideoOffered.setDescription("The aggregate basic video calls object is a metric indicating a count of active calls being handled by the CVP SIP service that have had video capability offered by the callers since the start of the system. Video capabilites are negotiated by caller and callee in order for two way video to occur on a call.")
_CcvpSipAggBasicVideoAnswered_Type = Counter64
_CcvpSipAggBasicVideoAnswered_Object = MibTableColumn
ccvpSipAggBasicVideoAnswered = _CcvpSipAggBasicVideoAnswered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 20),
    _CcvpSipAggBasicVideoAnswered_Type()
)
ccvpSipAggBasicVideoAnswered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipAggBasicVideoAnswered.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipAggBasicVideoAnswered.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpSipAggBasicVideoAnswered.setDescription("The interval basic video calls object is a metric indicating a count of calls that have been handled by the CVP SIP service that have been handled by an IVR or Agent capable of handling video services since the start of the system.")
_CcvpSipIntPostCallAnswered_Type = Gauge32
_CcvpSipIntPostCallAnswered_Object = MibTableColumn
ccvpSipIntPostCallAnswered = _CcvpSipIntPostCallAnswered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 21),
    _CcvpSipIntPostCallAnswered_Type()
)
ccvpSipIntPostCallAnswered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipIntPostCallAnswered.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipIntPostCallAnswered.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpSipIntPostCallAnswered.setDescription("The interval post call answered object is a metric indicating Number of Post Call Survey calls which were answered since the start of the system.")
_CcvpSipIntWhisperAnswered_Type = Gauge32
_CcvpSipIntWhisperAnswered_Object = MibTableColumn
ccvpSipIntWhisperAnswered = _CcvpSipIntWhisperAnswered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 22),
    _CcvpSipIntWhisperAnswered_Type()
)
ccvpSipIntWhisperAnswered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipIntWhisperAnswered.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipIntWhisperAnswered.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpSipIntWhisperAnswered.setDescription("The interval whisper answered object is a metric indicating Number of calls to the whisper service which were answered since the start of the system.")
_CcvpSipIntWhisperFailed_Type = Gauge32
_CcvpSipIntWhisperFailed_Object = MibTableColumn
ccvpSipIntWhisperFailed = _CcvpSipIntWhisperFailed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 23),
    _CcvpSipIntWhisperFailed_Type()
)
ccvpSipIntWhisperFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipIntWhisperFailed.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipIntWhisperFailed.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpSipIntWhisperFailed.setDescription("The interval whisper failed object is a metric indicating Number of calls to the whisper service which failed since the start of the system.")
_CcvpSipIntGreetingAnswered_Type = Gauge32
_CcvpSipIntGreetingAnswered_Object = MibTableColumn
ccvpSipIntGreetingAnswered = _CcvpSipIntGreetingAnswered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 24),
    _CcvpSipIntGreetingAnswered_Type()
)
ccvpSipIntGreetingAnswered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipIntGreetingAnswered.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipIntGreetingAnswered.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpSipIntGreetingAnswered.setDescription("The interval greeting answered object is a metric indicating Number of agent greeting playback calls which were answered since the start of the system.")
_CcvpSipIntGreetingFailed_Type = Gauge32
_CcvpSipIntGreetingFailed_Object = MibTableColumn
ccvpSipIntGreetingFailed = _CcvpSipIntGreetingFailed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 1, 1, 25),
    _CcvpSipIntGreetingFailed_Type()
)
ccvpSipIntGreetingFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpSipIntGreetingFailed.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipIntGreetingFailed.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpSipIntGreetingFailed.setDescription("The interval greeting failed object is a metric indicating Number of agent greeting playback calls which failed since the start of the system.")
_CcvpH323Table_Object = MibTable
ccvpH323Table = _CcvpH323Table_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2)
)
if mibBuilder.loadTexts:
    ccvpH323Table.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323Table.setDescription("The H.323 Service table lists each Customer Voice Portal (CVP) H.323 service configured on this server. This service is a software component which always resides on the CVP Call Server. The CVP H.323 service interacts with the CVP IVR service to relay call arrival, departure and transfer instructions between it and other H.323 devices. The CVP H.323 service is a legacy service used only in H.323- based deployments. Although this service started as a true, albeit incomplete, voice browser, its strength was its ability to effect complicated H.323 call control activities with the Gateway and the Cisco Call Manager. Over time, the VXML Gateway's IOS voice browser supplanted it as a voice interaction device and call control became its main focus. SIP is still a young protocol compared to H.323 and there are still certain capabilities which either the gateway, the Call Manager or the protocol itself does not yet support. Users who require these capabilities, as well as those who wish to upgrade without switching from H.323 to SIP will therefore continue to use the CVP H.323 service in place of the CVP SIP service. This table has a sparse dependent relationship with the Service table. The service index acts as the primary index, relating the entry to the corresponding entry in the Service table. The SNMP agent constructs this table at startup. Since services can only be added or deleted when the CVP application is stopped, service information table entries cannot be added to or deleted from the table either by the agent or the management station while the application is running. The agent will update service information table objects as their values change when the application is running. All objects in this table are read-only to the management station.")
_CcvpH323Entry_Object = MibTableRow
ccvpH323Entry = _CcvpH323Entry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1)
)
ccvpH323Entry.setIndexNames(
    (0, "CISCO-CVP-MIB", "ccvpServiceIndex"),
)
if mibBuilder.loadTexts:
    ccvpH323Entry.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323Entry.setDescription("Each entry represents a Customer Voice Portal (CVP) H.323 service configured on the server. The H.323 service interacts with the CVP IVR service to relay call arrival, departure and transfer instructions between it and other H.323 devices in the network.")
_CcvpH323RtCallsInProgress_Type = Gauge32
_CcvpH323RtCallsInProgress_Object = MibTableColumn
ccvpH323RtCallsInProgress = _CcvpH323RtCallsInProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 1),
    _CcvpH323RtCallsInProgress_Type()
)
ccvpH323RtCallsInProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323RtCallsInProgress.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323RtCallsInProgress.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpH323RtCallsInProgress.setDescription("The real-time calls in progress object represents the total number of internal call objects known to the Customer Voice Portal H.323 service. This object value should never exceed the value of the ShowMaxTotalCalls command in VBAdmin. A value greater than ShowMaxTotalCalls indicates a resource leak in the CVP H.323 service.")


class _CcvpH323RtMemoryInUse_Type(Gauge32):
    """Custom type ccvpH323RtMemoryInUse based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CcvpH323RtMemoryInUse_Type.__name__ = "Gauge32"
_CcvpH323RtMemoryInUse_Object = MibTableColumn
ccvpH323RtMemoryInUse = _CcvpH323RtMemoryInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 2),
    _CcvpH323RtMemoryInUse_Type()
)
ccvpH323RtMemoryInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323RtMemoryInUse.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323RtMemoryInUse.setUnits("percent")
if mibBuilder.loadTexts:
    ccvpH323RtMemoryInUse.setDescription("The real-time memory in use object represents the current virtual memory in use on the server, expressed as a percentage of total virtual memory. A steadily increasing value over time could indicate a memory leak in the CVP H.323 service.")
_CcvpH323IntArrivalRate_Type = Gauge32
_CcvpH323IntArrivalRate_Object = MibTableColumn
ccvpH323IntArrivalRate = _CcvpH323IntArrivalRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 3),
    _CcvpH323IntArrivalRate_Type()
)
ccvpH323IntArrivalRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntArrivalRate.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntArrivalRate.setUnits("calls per minute")
if mibBuilder.loadTexts:
    ccvpH323IntArrivalRate.setDescription("The interval arrival rate object indicates the maximum number of inbound calls arriving per minute to the Customer Voice Portal H.323 service during this interval period. This value represents the peak value over the interval period and is expressed as 'calls per minute'.")
_CcvpH323IntTransferRate_Type = Gauge32
_CcvpH323IntTransferRate_Object = MibTableColumn
ccvpH323IntTransferRate = _CcvpH323IntTransferRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 4),
    _CcvpH323IntTransferRate_Type()
)
ccvpH323IntTransferRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntTransferRate.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntTransferRate.setUnits("calls per minute")
if mibBuilder.loadTexts:
    ccvpH323IntTransferRate.setDescription("The interval transfer rate object indicates the maximum number of calls transferred per minute by the Customer Voice Portal H.323 service during this interval period. This value represents the peak value over the interval period and is expressed as 'calls transferred per minute'.")
_CcvpH323IntMaxNewCallLatency_Type = Gauge32
_CcvpH323IntMaxNewCallLatency_Object = MibTableColumn
ccvpH323IntMaxNewCallLatency = _CcvpH323IntMaxNewCallLatency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 5),
    _CcvpH323IntMaxNewCallLatency_Type()
)
ccvpH323IntMaxNewCallLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntMaxNewCallLatency.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntMaxNewCallLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccvpH323IntMaxNewCallLatency.setDescription("The interval maximum new call latency object represents the maximum elapsed time in milliseconds from when the Customer Voice Portal H.323 service sends a 'New Call' request to the ICM until the time when the H.323 service receives a response from the ICM. This value is expressed in milliseconds and indicates the high-water mark for the interval period.")
_CcvpH323IntAvgNewCallLatency_Type = Gauge32
_CcvpH323IntAvgNewCallLatency_Object = MibTableColumn
ccvpH323IntAvgNewCallLatency = _CcvpH323IntAvgNewCallLatency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 6),
    _CcvpH323IntAvgNewCallLatency_Type()
)
ccvpH323IntAvgNewCallLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntAvgNewCallLatency.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntAvgNewCallLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccvpH323IntAvgNewCallLatency.setDescription("The interval average new call latency object represents the average elapsed time in milliseconds from when the Customer Voice Portal H.323 service sends a 'New Call' request to the ICM until the time when the H.323 service receives a response from the ICM. This value is expressed in milliseconds and is averaged over the interval period.")
_CcvpH323IntMaxXferToAlert_Type = Gauge32
_CcvpH323IntMaxXferToAlert_Object = MibTableColumn
ccvpH323IntMaxXferToAlert = _CcvpH323IntMaxXferToAlert_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 7),
    _CcvpH323IntMaxXferToAlert_Type()
)
ccvpH323IntMaxXferToAlert.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntMaxXferToAlert.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntMaxXferToAlert.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccvpH323IntMaxXferToAlert.setDescription("The interval maximum transfer to alerting object holds the maximum amount of time elapsed for a transferred call to enter the 'alerting' state once transferred. This value is expressed in milliseconds and indicates the high-water mark for the interval period.")
_CcvpH323IntAvgXferToAlert_Type = Gauge32
_CcvpH323IntAvgXferToAlert_Object = MibTableColumn
ccvpH323IntAvgXferToAlert = _CcvpH323IntAvgXferToAlert_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 8),
    _CcvpH323IntAvgXferToAlert_Type()
)
ccvpH323IntAvgXferToAlert.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntAvgXferToAlert.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntAvgXferToAlert.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccvpH323IntAvgXferToAlert.setDescription("The interval average transfer to alerting object holds the average amount of time elapsed for a transferred call to enter the 'alerting' state once transferred. This value is expressed in milliseconds and is averaged over the interval period.")
_CcvpH323IntMaxXferToAnswer_Type = Gauge32
_CcvpH323IntMaxXferToAnswer_Object = MibTableColumn
ccvpH323IntMaxXferToAnswer = _CcvpH323IntMaxXferToAnswer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 9),
    _CcvpH323IntMaxXferToAnswer_Type()
)
ccvpH323IntMaxXferToAnswer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntMaxXferToAnswer.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntMaxXferToAnswer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccvpH323IntMaxXferToAnswer.setDescription("The interval maximum transfer to answer object holds the maximum amount of time elapsed for a transferred call to be answered at the destination once transferred. This value is expressed in milliseconds and indicates the high-water mark for the interval period.")
_CcvpH323IntAvgXferToAnswer_Type = Gauge32
_CcvpH323IntAvgXferToAnswer_Object = MibTableColumn
ccvpH323IntAvgXferToAnswer = _CcvpH323IntAvgXferToAnswer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 10),
    _CcvpH323IntAvgXferToAnswer_Type()
)
ccvpH323IntAvgXferToAnswer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntAvgXferToAnswer.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntAvgXferToAnswer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccvpH323IntAvgXferToAnswer.setDescription("The interval average transfer to answer object holds the average amount of time elapsed for a transferred call to be answered at the destination once transferred. This value is expressed in milliseconds and indicates the average time for the interval period.")
_CcvpH323IntNewCalls_Type = Gauge32
_CcvpH323IntNewCalls_Object = MibTableColumn
ccvpH323IntNewCalls = _CcvpH323IntNewCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 11),
    _CcvpH323IntNewCalls_Type()
)
ccvpH323IntNewCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntNewCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntNewCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpH323IntNewCalls.setDescription("The interval new calls object holds a count of new inbound calls handled by the Customer Voice Portal H.323 service during the interval period.")
_CcvpH323IntTransferred_Type = Gauge32
_CcvpH323IntTransferred_Object = MibTableColumn
ccvpH323IntTransferred = _CcvpH323IntTransferred_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 12),
    _CcvpH323IntTransferred_Type()
)
ccvpH323IntTransferred.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntTransferred.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntTransferred.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpH323IntTransferred.setDescription("The interval transferred object holds a count of calls that have been transferred by the Customer Voice Portal H.323 service during the interval period. The CVP H.323 service may do multiple transfers for a single call so the value may not be equal to the new calls object.")
_CcvpH323IntRedirected_Type = Gauge32
_CcvpH323IntRedirected_Object = MibTableColumn
ccvpH323IntRedirected = _CcvpH323IntRedirected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 13),
    _CcvpH323IntRedirected_Type()
)
ccvpH323IntRedirected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntRedirected.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntRedirected.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpH323IntRedirected.setDescription("The interval redirected object holds a count of calls that have been redirected by the Customer Voice Portal H.323 service. The H.323 service will only redirect calls when it is in an 'out of service' state. A redirected call means that the H.323 service did not accept the call. This allows the originating gateway to redirect the call to an alternate CVP H.323 server, if so configured in its dial-peers.")
_CcvpH323IntNotTransferred_Type = Gauge32
_CcvpH323IntNotTransferred_Object = MibTableColumn
ccvpH323IntNotTransferred = _CcvpH323IntNotTransferred_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 14),
    _CcvpH323IntNotTransferred_Type()
)
ccvpH323IntNotTransferred.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntNotTransferred.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntNotTransferred.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpH323IntNotTransferred.setDescription("The interval not transferred object holds a count of calls that could not be transferred by the Customer Voice Portal H.323 service during this interval. The CVP H.323 service was unable to transfer the call to a particular destination due to one of several factors: ring-no-answer; busy; incorrect configuration; call admission control (CAC) denials. It is a recoverable error if proper configuration elements have been put in place, such as ICM router requery, and/or gatekeeper alternate endpoints.")
_CcvpH323IntPromptsNotFound_Type = Gauge32
_CcvpH323IntPromptsNotFound_Object = MibTableColumn
ccvpH323IntPromptsNotFound = _CcvpH323IntPromptsNotFound_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 15),
    _CcvpH323IntPromptsNotFound_Type()
)
ccvpH323IntPromptsNotFound.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntPromptsNotFound.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntPromptsNotFound.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpH323IntPromptsNotFound.setDescription("The interval prompts not found object holds a count of calls to which prompts could not be played during this interval period. This is indicative of a failure within the solution for each of these calls. It could be caused by an ICM script error, a missing prompt, or failure of the HTTP media server.")
_CcvpH323IntCriticalMedia_Type = Gauge32
_CcvpH323IntCriticalMedia_Object = MibTableColumn
ccvpH323IntCriticalMedia = _CcvpH323IntCriticalMedia_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 16),
    _CcvpH323IntCriticalMedia_Type()
)
ccvpH323IntCriticalMedia.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntCriticalMedia.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntCriticalMedia.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpH323IntCriticalMedia.setDescription("The interval critical media object holds a count of calls to which critical media needed to be played during the interval period. This usually, but not always, indicates an abnormal termination of the caller. In some benign cases, it can be caused by improper ICM script termination practices.")
_CcvpH323IntCallsFinished_Type = Gauge32
_CcvpH323IntCallsFinished_Object = MibTableColumn
ccvpH323IntCallsFinished = _CcvpH323IntCallsFinished_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 17),
    _CcvpH323IntCallsFinished_Type()
)
ccvpH323IntCallsFinished.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntCallsFinished.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntCallsFinished.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpH323IntCallsFinished.setDescription("The interval calls finished object holds a count of calls to which the Customer Voice Portal H.323 service has completed servicing during the interval period. These calls have ended and are no longer being handled by the CVP H.323 service.")


class _CcvpH323IntMaxCpuUsage_Type(Gauge32):
    """Custom type ccvpH323IntMaxCpuUsage based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CcvpH323IntMaxCpuUsage_Type.__name__ = "Gauge32"
_CcvpH323IntMaxCpuUsage_Object = MibTableColumn
ccvpH323IntMaxCpuUsage = _CcvpH323IntMaxCpuUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 18),
    _CcvpH323IntMaxCpuUsage_Type()
)
ccvpH323IntMaxCpuUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntMaxCpuUsage.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntMaxCpuUsage.setUnits("percent")
if mibBuilder.loadTexts:
    ccvpH323IntMaxCpuUsage.setDescription("The interval maximum CPU usage object holds the maximum server central processing unit (CPU) usage for the Customer Voice Portal H.323 service during this particular interval period. The CPU usage value is expressed as a percentage of potential usage available is represents a high water mark of CPU usage during this interval.")


class _CcvpH323IntAvgCpuUsage_Type(Gauge32):
    """Custom type ccvpH323IntAvgCpuUsage based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CcvpH323IntAvgCpuUsage_Type.__name__ = "Gauge32"
_CcvpH323IntAvgCpuUsage_Object = MibTableColumn
ccvpH323IntAvgCpuUsage = _CcvpH323IntAvgCpuUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 2, 1, 19),
    _CcvpH323IntAvgCpuUsage_Type()
)
ccvpH323IntAvgCpuUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpH323IntAvgCpuUsage.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323IntAvgCpuUsage.setUnits("percent")
if mibBuilder.loadTexts:
    ccvpH323IntAvgCpuUsage.setDescription("The interval average CPU usage object holds the average server central processing unit (CPU) usage for the Customer Voice Portal H.323 service computed during this particular interval period. The CPU usage value is expressed as a percentage of potential usage available.")
_CcvpIvrTable_Object = MibTable
ccvpIvrTable = _CcvpIvrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3)
)
if mibBuilder.loadTexts:
    ccvpIvrTable.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrTable.setDescription("The IVR Service table lists each Customer Voice Portal Interactive Voice Response service configured on this server. Each entry in the table defines a separate IVR service; a single server is permitted to have multiple IVR services. The CVP IVR service is a software module which always resides int he CVP Call Server. The CVP IVR service is responsible for creating the VXML pages which implement the CVP Microapps based on 'Run Script' instructions received from the ICM. (The 'Run Script' instruction is part of the Service Control Interface offered with the GED-125 messaging protocol.) The service function as the VRU leg in ICM parlance and calls must be transferred to it from the SIP service in order to execute microapps. The VXML pages created by this module are sent to the VXML Gateway to be executed. In legacy deployments only -- those which use H.323 instead of SIP -- the CVP IVR service can act as the switch leg as well. The deployment includes a CVP H.3232 service which interacts with the CVP IVR service for call control activities. Calls still need to be transferred to a VRU leg before microapps can be executed, however, in legacy deployments, that transferred leg may end up using the same CVP IVR service as the switch leg. The CVP IVR service plays a significant role in implementing CVP's native failover mechanism -- those capabilities which can be achieved without a Content Services Switch -- for Media Servers, ASR/TTS Servers and CVP VoiceXML Servers. Up to two of each such server are supported and the CVP IVR service orchestrates retries and failover between them. This table has a sparse dependent relationship with the Service table. The service index acts as the primary index, relating the entry to the corresponding entry in the Service table. The SNMP agent constructs this table at startup. Since services can only be added or deleted when the CVP application is stopped, service information table entries cannot be added to or deleted from the table either by the agent or the management station while the application is running. The agent will update service information table objects as their values change when the application is running. All objects in this table are read-only to the management station.")
_CcvpIvrEntry_Object = MibTableRow
ccvpIvrEntry = _CcvpIvrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1)
)
ccvpIvrEntry.setIndexNames(
    (0, "CISCO-CVP-MIB", "ccvpServiceIndex"),
)
if mibBuilder.loadTexts:
    ccvpIvrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrEntry.setDescription("Each entry represents a Customer Voice Portal (CVP) Interactive Voice Response (IVR) service configured on the server. The IVR service is responsible for creating the VXML pages which implement the CVP microapps based on instructions received from the ICM.")
_CcvpIvrRtActiveCalls_Type = Gauge32
_CcvpIvrRtActiveCalls_Object = MibTableColumn
ccvpIvrRtActiveCalls = _CcvpIvrRtActiveCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 1),
    _CcvpIvrRtActiveCalls_Type()
)
ccvpIvrRtActiveCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrRtActiveCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrRtActiveCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIvrRtActiveCalls.setDescription("The real-time active calls object is a metric that indicates the current number of simultaneous calls being processed by the IVR service. This object value represents the real-time number of simultaneous calls being serviced by the IVR service.")
_CcvpIvrRtActiveHttpReqs_Type = Gauge32
_CcvpIvrRtActiveHttpReqs_Object = MibTableColumn
ccvpIvrRtActiveHttpReqs = _CcvpIvrRtActiveHttpReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 2),
    _CcvpIvrRtActiveHttpReqs_Type()
)
ccvpIvrRtActiveHttpReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrRtActiveHttpReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrRtActiveHttpReqs.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpIvrRtActiveHttpReqs.setDescription("The real-time active HTTP requests object is a metric that indicates the current number of simultaneous HTTP requests being processed by the IVR Service. This object value represents the real-time number of simultaneous HTTP requests being serviced by the IVR service.")
_CcvpIvrIntNewCalls_Type = Gauge32
_CcvpIvrIntNewCalls_Object = MibTableColumn
ccvpIvrIntNewCalls = _CcvpIvrIntNewCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 3),
    _CcvpIvrIntNewCalls_Type()
)
ccvpIvrIntNewCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrIntNewCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrIntNewCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIvrIntNewCalls.setDescription("The interval new calls object is a metric that counts the number of New Call requests received from the IOS Gateway or the CVP H323 service. A New Call includes the switch leg of the call and the IVR leg of the call. This object value reflects a count of the total number of New Call requests received by the IVR service during this interval.")
_CcvpIvrIntMaxActiveCalls_Type = Gauge32
_CcvpIvrIntMaxActiveCalls_Object = MibTableColumn
ccvpIvrIntMaxActiveCalls = _CcvpIvrIntMaxActiveCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 4),
    _CcvpIvrIntMaxActiveCalls_Type()
)
ccvpIvrIntMaxActiveCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxActiveCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxActiveCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxActiveCalls.setDescription("The interval maximum active calls object is a metric that indicates the maximum number of simulteneous calls being processed by the IVR service during this interval.")
_CcvpIvrIntCallsFinished_Type = Gauge32
_CcvpIvrIntCallsFinished_Object = MibTableColumn
ccvpIvrIntCallsFinished = _CcvpIvrIntCallsFinished_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 5),
    _CcvpIvrIntCallsFinished_Type()
)
ccvpIvrIntCallsFinished.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrIntCallsFinished.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrIntCallsFinished.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIvrIntCallsFinished.setDescription("A call is a metric that represents the switch leg of the CVP call and the IVR leg of the CVP call. When both legs of the call are finished, this object value will be incremented by one. The interval calls finished object is a metric that counts the number of CVP calls that have finished during this interval.")
_CcvpIvrIntAvgCallLatency_Type = Gauge32
_CcvpIvrIntAvgCallLatency_Object = MibTableColumn
ccvpIvrIntAvgCallLatency = _CcvpIvrIntAvgCallLatency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 6),
    _CcvpIvrIntAvgCallLatency_Type()
)
ccvpIvrIntAvgCallLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrIntAvgCallLatency.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrIntAvgCallLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccvpIvrIntAvgCallLatency.setDescription("The interval average call latency object is a metric that represents the average amount of time, in milliseconds, that elapsed for the IVR service to complete the processing of a New Call or Call Result request during this interval.")
_CcvpIvrIntMaxCallLatency_Type = Gauge32
_CcvpIvrIntMaxCallLatency_Object = MibTableColumn
ccvpIvrIntMaxCallLatency = _CcvpIvrIntMaxCallLatency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 7),
    _CcvpIvrIntMaxCallLatency_Type()
)
ccvpIvrIntMaxCallLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxCallLatency.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxCallLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxCallLatency.setDescription("The interval maximum call latency object is a metric that represents the maximum amount of time, in milliseconds, that elapsed for the IVR service to complete the processing of a New Call Request or a Call Result. Maximum call latency is the highest call latency value reached during this interval.")
_CcvpIvrIntMinCallLatency_Type = Gauge32
_CcvpIvrIntMinCallLatency_Object = MibTableColumn
ccvpIvrIntMinCallLatency = _CcvpIvrIntMinCallLatency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 8),
    _CcvpIvrIntMinCallLatency_Type()
)
ccvpIvrIntMinCallLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrIntMinCallLatency.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrIntMinCallLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ccvpIvrIntMinCallLatency.setDescription("The interval minimum call latency object is a metric that represents the least amount of time, in milliseconds, that elapsed for the IVR service to complete the processing of a New Call Request or a Call Result. Minimum call latency is the lowest call latency value seen during this interval.")
_CcvpIvrIntHttpReqs_Type = Gauge32
_CcvpIvrIntHttpReqs_Object = MibTableColumn
ccvpIvrIntHttpReqs = _CcvpIvrIntHttpReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 9),
    _CcvpIvrIntHttpReqs_Type()
)
ccvpIvrIntHttpReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrIntHttpReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrIntHttpReqs.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpIvrIntHttpReqs.setDescription("The interval HTTP requests object is a metric that represents the total number of HTTP Requests received by the IVR service during this interval.")
_CcvpIvrIntMaxActiveHttpReqs_Type = Gauge32
_CcvpIvrIntMaxActiveHttpReqs_Object = MibTableColumn
ccvpIvrIntMaxActiveHttpReqs = _CcvpIvrIntMaxActiveHttpReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 10),
    _CcvpIvrIntMaxActiveHttpReqs_Type()
)
ccvpIvrIntMaxActiveHttpReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxActiveHttpReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxActiveHttpReqs.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxActiveHttpReqs.setDescription("The interval maximum active HTTP requests object is a metric that represents the maximum simultaneous HTTP requests being processed by the IVR service during this interval.")
_CcvpIvrIntMaxHttpReqRate_Type = Gauge32
_CcvpIvrIntMaxHttpReqRate_Object = MibTableColumn
ccvpIvrIntMaxHttpReqRate = _CcvpIvrIntMaxHttpReqRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 11),
    _CcvpIvrIntMaxHttpReqRate_Type()
)
ccvpIvrIntMaxHttpReqRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxHttpReqRate.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxHttpReqRate.setUnits("requests per second")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxHttpReqRate.setDescription("The interval maximum HTTP request Rate is a metric that represents the maximum number of HTTP requests the IVR service received, per second, from a client. This object value is a high water mark.")
_CcvpIvrIntAvgHttpReqRate_Type = Gauge32
_CcvpIvrIntAvgHttpReqRate_Object = MibTableColumn
ccvpIvrIntAvgHttpReqRate = _CcvpIvrIntAvgHttpReqRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 12),
    _CcvpIvrIntAvgHttpReqRate_Type()
)
ccvpIvrIntAvgHttpReqRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrIntAvgHttpReqRate.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrIntAvgHttpReqRate.setUnits("requests per second")
if mibBuilder.loadTexts:
    ccvpIvrIntAvgHttpReqRate.setDescription("The interval average HTTP request rate object is the average number of HTTP requests the IVR service received per second during this interval.")
_CcvpIvrAggNewCalls_Type = Counter64
_CcvpIvrAggNewCalls_Object = MibTableColumn
ccvpIvrAggNewCalls = _CcvpIvrAggNewCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 13),
    _CcvpIvrAggNewCalls_Type()
)
ccvpIvrAggNewCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrAggNewCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrAggNewCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIvrAggNewCalls.setDescription("The aggregate new calls object is a metric that indicates the accumulated count of New Call requests received from the IOS Gateway or the CVP H323 service since system startup. A New Call includes the switch leg of the call and the IVR leg of the call.")
_CcvpIvrAggMaxActiveCalls_Type = Counter32
_CcvpIvrAggMaxActiveCalls_Object = MibTableColumn
ccvpIvrAggMaxActiveCalls = _CcvpIvrAggMaxActiveCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 14),
    _CcvpIvrAggMaxActiveCalls_Type()
)
ccvpIvrAggMaxActiveCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrAggMaxActiveCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrAggMaxActiveCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIvrAggMaxActiveCalls.setDescription("The aggregate maximum active calls object is the maximum number of simultaneous calls processed by the IVR service at any given time since system startup. This object value represents a high water mark.")
_CcvpIvrAggHttpReqs_Type = Counter64
_CcvpIvrAggHttpReqs_Object = MibTableColumn
ccvpIvrAggHttpReqs = _CcvpIvrAggHttpReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 15),
    _CcvpIvrAggHttpReqs_Type()
)
ccvpIvrAggHttpReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrAggHttpReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrAggHttpReqs.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpIvrAggHttpReqs.setDescription("The aggregate HTTP requests object is a metric that represents the total number of HTTP requests received from a client. This object value is the accumulated count of HTTP requests received by the IVR service since system startup.")
_CcvpIvrAggMaxHttpReqs_Type = Counter32
_CcvpIvrAggMaxHttpReqs_Object = MibTableColumn
ccvpIvrAggMaxHttpReqs = _CcvpIvrAggMaxHttpReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 16),
    _CcvpIvrAggMaxHttpReqs_Type()
)
ccvpIvrAggMaxHttpReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrAggMaxHttpReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrAggMaxHttpReqs.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpIvrAggMaxHttpReqs.setDescription("The aggregate maximum HTTP requests object represents the maximum number of active HTTP requests received since system startup. This object value is a high water.")
_CcvpIvrRtFullVideoCalls_Type = Gauge32
_CcvpIvrRtFullVideoCalls_Object = MibTableColumn
ccvpIvrRtFullVideoCalls = _CcvpIvrRtFullVideoCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 17),
    _CcvpIvrRtFullVideoCalls_Type()
)
ccvpIvrRtFullVideoCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrRtFullVideoCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrRtFullVideoCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIvrRtFullVideoCalls.setDescription("The real-time active full video calls object is a metric that indicates the current number of simultaneous full video calls being processed by the IVR service.")
_CcvpIvrIntFullVideoCalls_Type = Gauge32
_CcvpIvrIntFullVideoCalls_Object = MibTableColumn
ccvpIvrIntFullVideoCalls = _CcvpIvrIntFullVideoCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 18),
    _CcvpIvrIntFullVideoCalls_Type()
)
ccvpIvrIntFullVideoCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrIntFullVideoCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrIntFullVideoCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIvrIntFullVideoCalls.setDescription("The interval new full video calls object is a metric that counts the number of New Full Video Call requests received. The interval at which this object is updated is defined by ccvpServiceIntPeriod.")
_CcvpIvrAggFullVideoCalls_Type = Gauge32
_CcvpIvrAggFullVideoCalls_Object = MibTableColumn
ccvpIvrAggFullVideoCalls = _CcvpIvrAggFullVideoCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 19),
    _CcvpIvrAggFullVideoCalls_Type()
)
ccvpIvrAggFullVideoCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrAggFullVideoCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrAggFullVideoCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIvrAggFullVideoCalls.setDescription("The aggregate maximum active full video calls object is a metric that indicates the maximum number of simultaneous full video calls being processed by the IVR service during this interval.")
_CcvpIvrIntMaxFullVideoCalls_Type = Gauge32
_CcvpIvrIntMaxFullVideoCalls_Object = MibTableColumn
ccvpIvrIntMaxFullVideoCalls = _CcvpIvrIntMaxFullVideoCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 20),
    _CcvpIvrIntMaxFullVideoCalls_Type()
)
ccvpIvrIntMaxFullVideoCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxFullVideoCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxFullVideoCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIvrIntMaxFullVideoCalls.setDescription("The interval new full video calls object is a metric that indicates the accumulated count of New Full Video Call requests received since system startup. The interval at which this object is updated is defined by ccvpServiceIntPeriod.")
_CcvpIvrAggMaxFullVideoCalls_Type = Counter64
_CcvpIvrAggMaxFullVideoCalls_Object = MibTableColumn
ccvpIvrAggMaxFullVideoCalls = _CcvpIvrAggMaxFullVideoCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 21),
    _CcvpIvrAggMaxFullVideoCalls_Type()
)
ccvpIvrAggMaxFullVideoCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrAggMaxFullVideoCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrAggMaxFullVideoCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIvrAggMaxFullVideoCalls.setDescription("The aggregate maximum active full video calls object is the maximum number of simultaneous full video calls processed by the IVR service at any given time since system startup. This object value represents a high water mark.")
_CcvpIvrAggAgentPushedVideo_Type = Counter64
_CcvpIvrAggAgentPushedVideo_Object = MibTableColumn
ccvpIvrAggAgentPushedVideo = _CcvpIvrAggAgentPushedVideo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 22),
    _CcvpIvrAggAgentPushedVideo_Type()
)
ccvpIvrAggAgentPushedVideo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrAggAgentPushedVideo.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrAggAgentPushedVideo.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpIvrAggAgentPushedVideo.setDescription("The aggregate agent initiated video pushed object is a metric that indicates the accumulated count of video push requests received since system startup from Call Center agents.")
_CcvpIvrAggAgentInitiatedRecordings_Type = Counter64
_CcvpIvrAggAgentInitiatedRecordings_Object = MibTableColumn
ccvpIvrAggAgentInitiatedRecordings = _CcvpIvrAggAgentInitiatedRecordings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 23),
    _CcvpIvrAggAgentInitiatedRecordings_Type()
)
ccvpIvrAggAgentInitiatedRecordings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrAggAgentInitiatedRecordings.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrAggAgentInitiatedRecordings.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpIvrAggAgentInitiatedRecordings.setDescription("The aggregate agent initiated video recording object is a metric that indicates the accumulated count of start video recording requests received since system startup from Call Center agents.")
_CcvpIvrAggAgentVCRControlInvocations_Type = Counter64
_CcvpIvrAggAgentVCRControlInvocations_Object = MibTableColumn
ccvpIvrAggAgentVCRControlInvocations = _CcvpIvrAggAgentVCRControlInvocations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 3, 1, 24),
    _CcvpIvrAggAgentVCRControlInvocations_Type()
)
ccvpIvrAggAgentVCRControlInvocations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIvrAggAgentVCRControlInvocations.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrAggAgentVCRControlInvocations.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpIvrAggAgentVCRControlInvocations.setDescription("The aggregate agent initiated video VCR control object is a metric that indicates the accumulated count of video VCR control requests received since system startup from Call Center agents.")
_CcvpIcmTable_Object = MibTable
ccvpIcmTable = _CcvpIcmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4)
)
if mibBuilder.loadTexts:
    ccvpIcmTable.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmTable.setDescription("The ICM Service table lists each Customer Voice Portal ICM service configured on this server. Each entry in the table defines a separate ICM service. The CVP ICM service is responsible for all communication between CVP components and the Intelligent Contact Management (ICM) application. The CVP ICM service implements the GED-125 Service Control Interface (SCI) protocol, and sends and receives messages on behalf of the CVP SIP service, the CVP IVR service, and the CVP VoiceXML service. Users do not explicitly install the CVP ICM Subsystem; it is installed and activated automatically in the CVP Call Server and the CVP VoiceXML Server. This service is visible at the CVP Operations Server, however, since it does require a small amount of configuration. This table has a sparse dependent relationship with the Service table. The service index acts as the primary index, relating the entry to the corresponding entry in the Service table. The SNMP agent constructs this table at startup. Since services can only be added or deleted when the CVP application is stopped, service information table entries cannot be added to or deleted from the table either by the agent or the management station while the application is running. The agent will update service information table objects as their values change when the application is running. All objects in this table are read-only to the management station.")
_CcvpIcmEntry_Object = MibTableRow
ccvpIcmEntry = _CcvpIcmEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1)
)
ccvpIcmEntry.setIndexNames(
    (0, "CISCO-CVP-MIB", "ccvpServiceIndex"),
)
if mibBuilder.loadTexts:
    ccvpIcmEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmEntry.setDescription("Each entry represents a Customer Voice Portal (CVP) ICM service configured on the server. The ICM service is responsible for all communication between CVP components and ICM.")
_CcvpIcmRtActiveCalls_Type = Gauge32
_CcvpIcmRtActiveCalls_Object = MibTableColumn
ccvpIcmRtActiveCalls = _CcvpIcmRtActiveCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 1),
    _CcvpIcmRtActiveCalls_Type()
)
ccvpIcmRtActiveCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveCalls.setDescription("The real-time active calls object is a real-time snapshot metric indicating the current number of calls being processed by the Intelligent Contact Management (ICM) application. This object value represents a count of calls currently being serviced by the ICM for follow-on routing to a contact center agent.")
_CcvpIcmRtActiveSIPCallLegs_Type = Gauge32
_CcvpIcmRtActiveSIPCallLegs_Object = MibTableColumn
ccvpIcmRtActiveSIPCallLegs = _CcvpIcmRtActiveSIPCallLegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 2),
    _CcvpIcmRtActiveSIPCallLegs_Type()
)
ccvpIcmRtActiveSIPCallLegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveSIPCallLegs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveSIPCallLegs.setUnits("call legs")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveSIPCallLegs.setDescription("The Intelligent Contact Management (ICM) application has the ability to accept Voice over IP (VoIP) calls that originate via the Session Initiation Protocol (SIP) or H.323 protocol. The real-time active SIP call legs object is a real-time snapshot metric indicating the current number of calls received by the ICM application via SIP.")
_CcvpIcmRtActiveH323CallLegs_Type = Gauge32
_CcvpIcmRtActiveH323CallLegs_Object = MibTableColumn
ccvpIcmRtActiveH323CallLegs = _CcvpIcmRtActiveH323CallLegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 3),
    _CcvpIcmRtActiveH323CallLegs_Type()
)
ccvpIcmRtActiveH323CallLegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveH323CallLegs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveH323CallLegs.setUnits("call legs")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveH323CallLegs.setDescription("The Intelligent Contact Management (ICM) application has the ability to accept Voice over IP (VoIP)Calls that originate via the Session Initiation Protocol (SIP) or H.323 protocol. The real-time active H323 call legs object is a real-time snapshot metric indicating the current number of calls received by the Intelligent Contact Management (ICM) application via the H.323 protocol.")
_CcvpIcmRtActiveVRUCallLegs_Type = Gauge32
_CcvpIcmRtActiveVRUCallLegs_Object = MibTableColumn
ccvpIcmRtActiveVRUCallLegs = _CcvpIcmRtActiveVRUCallLegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 4),
    _CcvpIcmRtActiveVRUCallLegs_Type()
)
ccvpIcmRtActiveVRUCallLegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveVRUCallLegs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveVRUCallLegs.setUnits("call legs")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveVRUCallLegs.setDescription("The real-time active VRU call legs object is a real-time snapshot metric indicating the current number of calls receiving Voice Response Unit (VRU) treatment from the Intelligent Contact Management (ICM) application. The VRU treatment includes playing pre-recorded messages, asking for Caller Entered Digits (CED) or speech recognition techniques to understand the caller's spoken request.")
_CcvpIcmRtActiveICMLookupReqs_Type = Gauge32
_CcvpIcmRtActiveICMLookupReqs_Object = MibTableColumn
ccvpIcmRtActiveICMLookupReqs = _CcvpIcmRtActiveICMLookupReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 5),
    _CcvpIcmRtActiveICMLookupReqs_Type()
)
ccvpIcmRtActiveICMLookupReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveICMLookupReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveICMLookupReqs.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpIcmRtActiveICMLookupReqs.setDescription("Calls orginating in an external VXML (Voice XML) server need call routing instructions from the Intelligent Contact Management (ICM) application. The real-time active ICM lookup requests object is a specific snapshot metric indicating the current number of external VXML server call routing requests sent to the ICM application.")
_CcvpIcmIntNewCalls_Type = Gauge32
_CcvpIcmIntNewCalls_Object = MibTableColumn
ccvpIcmIntNewCalls = _CcvpIcmIntNewCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 6),
    _CcvpIcmIntNewCalls_Type()
)
ccvpIcmIntNewCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmIntNewCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmIntNewCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIcmIntNewCalls.setDescription("The interval new calls object is an interval specific snapshot metric indicating the number of new calls received by the Intelligent Contact Management (ICM) application for follow-on Voice Response Unit (VRU) treatment and routing to a contact center agent.")
_CcvpIcmIntSipCallLegs_Type = Gauge32
_CcvpIcmIntSipCallLegs_Object = MibTableColumn
ccvpIcmIntSipCallLegs = _CcvpIcmIntSipCallLegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 7),
    _CcvpIcmIntSipCallLegs_Type()
)
ccvpIcmIntSipCallLegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmIntSipCallLegs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmIntSipCallLegs.setUnits("call legs")
if mibBuilder.loadTexts:
    ccvpIcmIntSipCallLegs.setDescription("The Intelligent Contact Management (ICM) application has the ability to accept Voice over IP (VoIP) calls that originate via the Session Initiation Protocol (SIP) or H.323 protocol. The interval SIP call legs object is an interval specific snapshot metric indicating the number of calls received by the ICM application via SIP during this interval period.")
_CcvpIcmIntH323CallLegs_Type = Gauge32
_CcvpIcmIntH323CallLegs_Object = MibTableColumn
ccvpIcmIntH323CallLegs = _CcvpIcmIntH323CallLegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 8),
    _CcvpIcmIntH323CallLegs_Type()
)
ccvpIcmIntH323CallLegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmIntH323CallLegs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmIntH323CallLegs.setUnits("call legs")
if mibBuilder.loadTexts:
    ccvpIcmIntH323CallLegs.setDescription("The Intelligent Contact Management (ICM) application has the ability to accept Voice over IP (VoIP) calls that originate via the Session Initiation Protocol (SIP) or H.323 protocol. The interval H323 call legs object is an interval specific snapshot metric indicating the number of calls received by the ICM application via the H.323 protocol during this interval period.")
_CcvpIcmIntVruCallLegs_Type = Gauge32
_CcvpIcmIntVruCallLegs_Object = MibTableColumn
ccvpIcmIntVruCallLegs = _CcvpIcmIntVruCallLegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 9),
    _CcvpIcmIntVruCallLegs_Type()
)
ccvpIcmIntVruCallLegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmIntVruCallLegs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmIntVruCallLegs.setUnits("call legs")
if mibBuilder.loadTexts:
    ccvpIcmIntVruCallLegs.setDescription("The interval VRU call legs object is an interval specific snapshot metric indicating the number of calls receiving Voice Response Unit (VRU) treatment from the Intelligent Contact Management (ICM) application during this interval period. The VRU treatment includes playing pre-recorded messages, asking for Caller Entered Digits (CED) or speech recognition techniques to understand the caller's spoken request.")
_CcvpIcmIntIcmLookupReqs_Type = Gauge32
_CcvpIcmIntIcmLookupReqs_Object = MibTableColumn
ccvpIcmIntIcmLookupReqs = _CcvpIcmIntIcmLookupReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 10),
    _CcvpIcmIntIcmLookupReqs_Type()
)
ccvpIcmIntIcmLookupReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmIntIcmLookupReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmIntIcmLookupReqs.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpIcmIntIcmLookupReqs.setDescription("Calls orginating in an external VXML (Voice XML) Server need call routing instructions from the Intelligent Contact Management (ICM) application. The interval ICM lookup requests object is an interval specific metric indicating the number of external VXML Server call routing requests sent to the ICM application during this interval period.")
_CcvpIcmAggCalls_Type = Counter64
_CcvpIcmAggCalls_Object = MibTableColumn
ccvpIcmAggCalls = _CcvpIcmAggCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 11),
    _CcvpIcmAggCalls_Type()
)
ccvpIcmAggCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmAggCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmAggCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIcmAggCalls.setDescription("The aggregate calls object is a metric indicating the total number of new calls received by the Intelligent Contact Management (ICM) application for follow-on Voice Response Unit (VRU) treatment and routing to a contact center agent since system start time.")
_CcvpIcmAggSipCallLegs_Type = Counter64
_CcvpIcmAggSipCallLegs_Object = MibTableColumn
ccvpIcmAggSipCallLegs = _CcvpIcmAggSipCallLegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 12),
    _CcvpIcmAggSipCallLegs_Type()
)
ccvpIcmAggSipCallLegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmAggSipCallLegs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmAggSipCallLegs.setUnits("call legs")
if mibBuilder.loadTexts:
    ccvpIcmAggSipCallLegs.setDescription("The Intelligent Contact Management (ICM) application has the ability to accept Voice over IP (VoIP) calls that originate via the Session Initiation Protocol (SIP) or H.323 protocol. The aggregate SIP call legs object is a metric indicating the total number of calls received by the ICM application via SIP since system start time.")
_CcvpIcmAggH323CallLegs_Type = Counter64
_CcvpIcmAggH323CallLegs_Object = MibTableColumn
ccvpIcmAggH323CallLegs = _CcvpIcmAggH323CallLegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 13),
    _CcvpIcmAggH323CallLegs_Type()
)
ccvpIcmAggH323CallLegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmAggH323CallLegs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmAggH323CallLegs.setUnits("call legs")
if mibBuilder.loadTexts:
    ccvpIcmAggH323CallLegs.setDescription("The Intelligent Contact Management (ICM) application has the ability to accept Voice over IP (VoIP) calls that originate via the Session Initiation Protocol (SIP) or H.323 protocol. The aggregate H323 call legs object is a metric indicating the total number of calls received by the ICM application via the H.323 protocol since system start time.")
_CcvpIcmAggVruCallLegs_Type = Counter64
_CcvpIcmAggVruCallLegs_Object = MibTableColumn
ccvpIcmAggVruCallLegs = _CcvpIcmAggVruCallLegs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 14),
    _CcvpIcmAggVruCallLegs_Type()
)
ccvpIcmAggVruCallLegs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmAggVruCallLegs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmAggVruCallLegs.setUnits("call legs")
if mibBuilder.loadTexts:
    ccvpIcmAggVruCallLegs.setDescription("The aggregate VRU call legs object is a metric indicating the total number of calls that have received Voice Response Unit (VRU) treatment from the Intelligent Contact Management (ICM) application since system start time. The VRU treatment includes playing pre-recorded messages, asking for Caller Entered Digits (CED) or speech recognition techniques to understand the caller's spoken request.")
_CcvpIcmAggIcmLookupReqs_Type = Counter64
_CcvpIcmAggIcmLookupReqs_Object = MibTableColumn
ccvpIcmAggIcmLookupReqs = _CcvpIcmAggIcmLookupReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 15),
    _CcvpIcmAggIcmLookupReqs_Type()
)
ccvpIcmAggIcmLookupReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmAggIcmLookupReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmAggIcmLookupReqs.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpIcmAggIcmLookupReqs.setDescription("Calls orginating in an external VXML (Voice XML) Server need call routing instructions from the Intelligent Contact Management (ICM) application. The aggregate ICM lookup requests object is a metric indicating the total number of external VXML server call routing requests sent to the ICM application since system start time.")
_CcvpIcmRtFullVideoCalls_Type = Gauge32
_CcvpIcmRtFullVideoCalls_Object = MibTableColumn
ccvpIcmRtFullVideoCalls = _CcvpIcmRtFullVideoCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 16),
    _CcvpIcmRtFullVideoCalls_Type()
)
ccvpIcmRtFullVideoCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmRtFullVideoCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmRtFullVideoCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIcmRtFullVideoCalls.setDescription("The real-time full video calls object is a real-time snapshot metric indicating the current number of calls being processed by the Intelligent Contact Management (ICM) application that offer full video capabilities. Full video capabilities include video calls to IVR and Agents.")
_CcvpIcmRtOfferedBasicVideoCalls_Type = Gauge32
_CcvpIcmRtOfferedBasicVideoCalls_Object = MibTableColumn
ccvpIcmRtOfferedBasicVideoCalls = _CcvpIcmRtOfferedBasicVideoCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 17),
    _CcvpIcmRtOfferedBasicVideoCalls_Type()
)
ccvpIcmRtOfferedBasicVideoCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmRtOfferedBasicVideoCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmRtOfferedBasicVideoCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIcmRtOfferedBasicVideoCalls.setDescription("The real-time offered basic video calls object is a real-time snapshot metric indicating the current number of calls being processed by the Intelligent Contact Management (ICM) application that offer basic video capabilities. Basic video capabilities include video calls to Agents, but not to IVR.")
_CcvpIcmRtAcceptedBasicVideoCalls_Type = Gauge32
_CcvpIcmRtAcceptedBasicVideoCalls_Object = MibTableColumn
ccvpIcmRtAcceptedBasicVideoCalls = _CcvpIcmRtAcceptedBasicVideoCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 18),
    _CcvpIcmRtAcceptedBasicVideoCalls_Type()
)
ccvpIcmRtAcceptedBasicVideoCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmRtAcceptedBasicVideoCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmRtAcceptedBasicVideoCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIcmRtAcceptedBasicVideoCalls.setDescription("The real-time accepted basic video calls object is a real-time snapshot metric indicating the current number of calls being processed by the Intelligent Contact Management (ICM) application that have been accepted for using basic video capabilities. Basic video capabilities include video calls to Agents, but not to IVR.")
_CcvpIcmIntFullVideoCalls_Type = Gauge32
_CcvpIcmIntFullVideoCalls_Object = MibTableColumn
ccvpIcmIntFullVideoCalls = _CcvpIcmIntFullVideoCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 19),
    _CcvpIcmIntFullVideoCalls_Type()
)
ccvpIcmIntFullVideoCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmIntFullVideoCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmIntFullVideoCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIcmIntFullVideoCalls.setDescription("The interval full video calls object is an interval snapshot metric indicating the number of calls being processed by the Intelligent Contact Management (ICM) application that offer full video capabilities. Full video capabilities include video calls to IVR and Agents. The interval at which this object is updated is defined by ccvpServiceIntPeriod.")
_CcvpIcmIntOfferedBasicVideoCalls_Type = Gauge32
_CcvpIcmIntOfferedBasicVideoCalls_Object = MibTableColumn
ccvpIcmIntOfferedBasicVideoCalls = _CcvpIcmIntOfferedBasicVideoCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 20),
    _CcvpIcmIntOfferedBasicVideoCalls_Type()
)
ccvpIcmIntOfferedBasicVideoCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmIntOfferedBasicVideoCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmIntOfferedBasicVideoCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIcmIntOfferedBasicVideoCalls.setDescription("The interval offered basic video calls object is an interval snapshot metric indicating the number of calls being processed by the Intelligent Contact Management (ICM) application that offer basic video capabilities. Basic video capabilities include video calls to Agents, but not to IVR. The interval at which this object is updated is defined by ccvpServiceIntPeriod.")
_CcvpIcmIntAcceptedBasicVideoCalls_Type = Gauge32
_CcvpIcmIntAcceptedBasicVideoCalls_Object = MibTableColumn
ccvpIcmIntAcceptedBasicVideoCalls = _CcvpIcmIntAcceptedBasicVideoCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 21),
    _CcvpIcmIntAcceptedBasicVideoCalls_Type()
)
ccvpIcmIntAcceptedBasicVideoCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmIntAcceptedBasicVideoCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmIntAcceptedBasicVideoCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIcmIntAcceptedBasicVideoCalls.setDescription("The interval accepted basic video calls object is an interval snapshot metric indicating the number of calls being processed by the Intelligent Contact Management (ICM) application that have been accepted for using basic video capabilities. Basic video capabilities include video calls to Agents, but not to IVR. The interval at which this object is updated is defined by ccvpServiceIntPeriod.")
_CcvpIcmAggFullVideoCalls_Type = Counter64
_CcvpIcmAggFullVideoCalls_Object = MibTableColumn
ccvpIcmAggFullVideoCalls = _CcvpIcmAggFullVideoCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 22),
    _CcvpIcmAggFullVideoCalls_Type()
)
ccvpIcmAggFullVideoCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmAggFullVideoCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmAggFullVideoCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIcmAggFullVideoCalls.setDescription("The aggregate full video calls object is a metric indicating the number of calls being processed by the Intelligent Contact Management (ICM) application that offer full video capabilities since the start of the system. Full video capabilities include video calls to IVR and Agents.")
_CcvpIcmAggOfferedBasicVideoCalls_Type = Counter64
_CcvpIcmAggOfferedBasicVideoCalls_Object = MibTableColumn
ccvpIcmAggOfferedBasicVideoCalls = _CcvpIcmAggOfferedBasicVideoCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 23),
    _CcvpIcmAggOfferedBasicVideoCalls_Type()
)
ccvpIcmAggOfferedBasicVideoCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmAggOfferedBasicVideoCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmAggOfferedBasicVideoCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIcmAggOfferedBasicVideoCalls.setDescription("The aggregate offered basic video calls object is a metric indicating the number of calls being processed by the Intelligent Contact Management (ICM) application that offer basic video capabilities since the start of the system. Basic video capabilities include video calls to Agents, but not to IVR.")
_CcvpIcmAggAcceptedBasicVideoCalls_Type = Counter64
_CcvpIcmAggAcceptedBasicVideoCalls_Object = MibTableColumn
ccvpIcmAggAcceptedBasicVideoCalls = _CcvpIcmAggAcceptedBasicVideoCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 4, 1, 24),
    _CcvpIcmAggAcceptedBasicVideoCalls_Type()
)
ccvpIcmAggAcceptedBasicVideoCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpIcmAggAcceptedBasicVideoCalls.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmAggAcceptedBasicVideoCalls.setUnits("calls")
if mibBuilder.loadTexts:
    ccvpIcmAggAcceptedBasicVideoCalls.setDescription("The interval accepted basic video calls object is a metric indicating the number of calls being processed by the Intelligent Contact Management (ICM) application that have been accepted for using basic video capabilities since the start of the system. Basic video capabilities include video calls to Agents, but not to IVR.")
_CcvpReptTable_Object = MibTable
ccvpReptTable = _CcvpReptTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 5)
)
if mibBuilder.loadTexts:
    ccvpReptTable.setStatus("current")
if mibBuilder.loadTexts:
    ccvpReptTable.setDescription("The Reporting service table lists each Customer Voice Portal reporting service configured on this server. The CVP Reporting Server houses the CVP Reporting service as well as a database management system to persist data. The CVP reporting service receives reporting events from the CVP IVR service, the CVP SIP service, and the CVP VoiceXML service. The service is deployed together with a database management system and it transforms and writes this reporting data into that database. The database schema is prescribed by the CVP product, but it is an open schema in that customers may develop custom reports based on it. There can only be one CVP Reporting Server in a deployment. This does not represent a single point of failure however, because data safety and security are provided by the database management system, and temporary outages are tolerated due to persistent buffering of information on the source components. This table has a sparse dependent relationship with the Service table. The service index acts as the primary index, relating the entry to the corresponding entry in the Service table. The SNMP agent constructs this table at startup. Since services can only be added or deleted when the CVP application is stopped, service information table entries cannot be added to or deleted from the table either by the agent or the management station while the application is running. The agent will update service information table objects as their values change when the application is running. All objects in this table are read-only to the management station.")
_CcvpReptEntry_Object = MibTableRow
ccvpReptEntry = _CcvpReptEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 5, 1)
)
ccvpReptEntry.setIndexNames(
    (0, "CISCO-CVP-MIB", "ccvpServiceIndex"),
)
if mibBuilder.loadTexts:
    ccvpReptEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccvpReptEntry.setDescription("Each entry represents a Customer Voice Portal Reporting service configured on the server. The Reporting service receives reporting events from the CVP IVR service, the CVP SIP service, and the CVP VoiceXML service.")
_CcvpReptIntVxmlEvents_Type = Gauge32
_CcvpReptIntVxmlEvents_Object = MibTableColumn
ccvpReptIntVxmlEvents = _CcvpReptIntVxmlEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 5, 1, 1),
    _CcvpReptIntVxmlEvents_Type()
)
ccvpReptIntVxmlEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpReptIntVxmlEvents.setStatus("current")
if mibBuilder.loadTexts:
    ccvpReptIntVxmlEvents.setUnits("events")
if mibBuilder.loadTexts:
    ccvpReptIntVxmlEvents.setDescription("The interval VXML events object is an interval metric indicating the total number of reporting events received from the VXML service during the interval. For each reporting event received from the VXML service, this object value will be increased by one.")
_CcvpReptIntSipEvents_Type = Gauge32
_CcvpReptIntSipEvents_Object = MibTableColumn
ccvpReptIntSipEvents = _CcvpReptIntSipEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 5, 1, 2),
    _CcvpReptIntSipEvents_Type()
)
ccvpReptIntSipEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpReptIntSipEvents.setStatus("current")
if mibBuilder.loadTexts:
    ccvpReptIntSipEvents.setUnits("events")
if mibBuilder.loadTexts:
    ccvpReptIntSipEvents.setDescription("The interval SIP events object is an interval metric indicating the total number of reporting events received from the SIP service during the interval. For each reporting event received from the SIP service, this metric will be increased by one.")
_CcvpReptIntIvrEvents_Type = Gauge32
_CcvpReptIntIvrEvents_Object = MibTableColumn
ccvpReptIntIvrEvents = _CcvpReptIntIvrEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 5, 1, 3),
    _CcvpReptIntIvrEvents_Type()
)
ccvpReptIntIvrEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpReptIntIvrEvents.setStatus("current")
if mibBuilder.loadTexts:
    ccvpReptIntIvrEvents.setUnits("events")
if mibBuilder.loadTexts:
    ccvpReptIntIvrEvents.setDescription("The interval IVR events object is an interval metric indicating the total number of reporting events received from the IVR service during the interval. For each reporting event received from the IVR service, this object value will be increased by one.")
_CcvpReptIntDatabaseWrites_Type = Gauge32
_CcvpReptIntDatabaseWrites_Object = MibTableColumn
ccvpReptIntDatabaseWrites = _CcvpReptIntDatabaseWrites_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 5, 1, 4),
    _CcvpReptIntDatabaseWrites_Type()
)
ccvpReptIntDatabaseWrites.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpReptIntDatabaseWrites.setStatus("current")
if mibBuilder.loadTexts:
    ccvpReptIntDatabaseWrites.setUnits("writes")
if mibBuilder.loadTexts:
    ccvpReptIntDatabaseWrites.setDescription("The interval database writes object is an interval metric indicating the total number of writes to the database made by the reporting service during the interval. For each write to the database by the reporting service, this object value will be increased by one.")
_CcvpReptAggVxmlEvents_Type = Counter64
_CcvpReptAggVxmlEvents_Object = MibTableColumn
ccvpReptAggVxmlEvents = _CcvpReptAggVxmlEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 5, 1, 5),
    _CcvpReptAggVxmlEvents_Type()
)
ccvpReptAggVxmlEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpReptAggVxmlEvents.setStatus("current")
if mibBuilder.loadTexts:
    ccvpReptAggVxmlEvents.setUnits("events")
if mibBuilder.loadTexts:
    ccvpReptAggVxmlEvents.setDescription("The aggregate VXML events object is a metric indicating the total number of reporting events received from the VXML service since startup. For each reporting event received from the VXML service, this object value will be increased by one.")
_CcvpReptAggSipEvents_Type = Counter64
_CcvpReptAggSipEvents_Object = MibTableColumn
ccvpReptAggSipEvents = _CcvpReptAggSipEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 5, 1, 6),
    _CcvpReptAggSipEvents_Type()
)
ccvpReptAggSipEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpReptAggSipEvents.setStatus("current")
if mibBuilder.loadTexts:
    ccvpReptAggSipEvents.setUnits("events")
if mibBuilder.loadTexts:
    ccvpReptAggSipEvents.setDescription("The aggregate SIP events object is a metric indicating the total number of reporting events received from the SIP service since startup. For each reporting event received from the SIP service, this object value will be increased by one.")
_CcvpReptAggIvrEvents_Type = Counter64
_CcvpReptAggIvrEvents_Object = MibTableColumn
ccvpReptAggIvrEvents = _CcvpReptAggIvrEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 5, 1, 7),
    _CcvpReptAggIvrEvents_Type()
)
ccvpReptAggIvrEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpReptAggIvrEvents.setStatus("current")
if mibBuilder.loadTexts:
    ccvpReptAggIvrEvents.setUnits("events")
if mibBuilder.loadTexts:
    ccvpReptAggIvrEvents.setDescription("The aggregate IVR events object is a metric indicating the total number of reporting events received from the IVR service since startup. For each reporting event received from the IVR service, this object value will be increased by one.")
_CcvpReptAggDatabaseWrites_Type = Counter64
_CcvpReptAggDatabaseWrites_Object = MibTableColumn
ccvpReptAggDatabaseWrites = _CcvpReptAggDatabaseWrites_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 5, 1, 8),
    _CcvpReptAggDatabaseWrites_Type()
)
ccvpReptAggDatabaseWrites.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpReptAggDatabaseWrites.setStatus("current")
if mibBuilder.loadTexts:
    ccvpReptAggDatabaseWrites.setUnits("writes")
if mibBuilder.loadTexts:
    ccvpReptAggDatabaseWrites.setDescription("The aggregate database writes object is a metric indicating the total number of writes to the database made by the reporting service since startup. For each write to the database by the reporting service, this object value will be increased by one.")
_CcvpVxmlTable_Object = MibTable
ccvpVxmlTable = _CcvpVxmlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6)
)
if mibBuilder.loadTexts:
    ccvpVxmlTable.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlTable.setDescription("The Voice XML Service table lists each Customer Voice Portal Voice XML service installed and configured on this server. The CVP VXML server includes both the CVP VXML service and the VXML server software that executes complex IVR applications by exchanging VoiceXML pages with the VXML Gateway?s built-in voice browser. Like almost all other CVP product components, it runs within a J2EE application server environment such as Tomcat, and many customers add their own custom-built or off-the-shelf J2EE components to interact with back-end hosts and services. CVP VoiceXML Server applications are written using the CVP VoiceXML Studio, and deployed to the Server for execution. They are invoked on an as-needed basis by a special microapp which must be executed from within the ICM routing script. The VXML Server may also be deployed in a standalone configuration ?- one which includes no ICM components. In this model, applications are invoked as a direct result of calls arriving in the VXML Gateway, and a single post-application transfer is allowed. Users may add the CVP VXML service software. This affords standalone applications the additional ability to forward reporting events to a CVP Reporting Server, and to make ancillary routing requests and exchange call context information with an ICM if one is present. However, the integration with ICM is nominal. This table has a sparse dependent relationship with the Service table. The service index acts as the primary index, relating the entry to the corresponding entry in the Service table. The SNMP agent constructs this table at startup. Since services can only be added or deleted when the CVP application is stopped, service information table entries cannot be added to or deleted from the table either by the agent or the management station while the application is running. The agent will update service information table objects as their values change when the application is running. All objects in this table are read-only to the management station.")
_CcvpVxmlEntry_Object = MibTableRow
ccvpVxmlEntry = _CcvpVxmlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1)
)
ccvpVxmlEntry.setIndexNames(
    (0, "CISCO-CVP-MIB", "ccvpServiceIndex"),
)
if mibBuilder.loadTexts:
    ccvpVxmlEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlEntry.setDescription("Each entry represents a Customer Voice Portal (CVP) Voice XML service configured on the server. The Voice XML service affords standalone applications the additional ability to forward reporting events to a CVP reporting server, and to make ancillary routing requests and exchange call context information with an ICM if one is present.")
_CcvpVxmlRtActiveSessions_Type = Gauge32
_CcvpVxmlRtActiveSessions_Object = MibTableColumn
ccvpVxmlRtActiveSessions = _CcvpVxmlRtActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1, 1),
    _CcvpVxmlRtActiveSessions_Type()
)
ccvpVxmlRtActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVxmlRtActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlRtActiveSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    ccvpVxmlRtActiveSessions.setDescription("The real-time active sessions object is a real time snapshot metric indicating a count of the number of current sessions being handled by the CVP VXML service.")
_CcvpVxmlRtActiveIcmLookups_Type = Gauge32
_CcvpVxmlRtActiveIcmLookups_Object = MibTableColumn
ccvpVxmlRtActiveIcmLookups = _CcvpVxmlRtActiveIcmLookups_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1, 2),
    _CcvpVxmlRtActiveIcmLookups_Type()
)
ccvpVxmlRtActiveIcmLookups.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVxmlRtActiveIcmLookups.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlRtActiveIcmLookups.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpVxmlRtActiveIcmLookups.setDescription("The real-time active ICM lookups object is a real time snapshot metric indicating the number of current ICM lookup requests being handled by the CVP VXML service.")
_CcvpVxmlIntSessions_Type = Gauge32
_CcvpVxmlIntSessions_Object = MibTableColumn
ccvpVxmlIntSessions = _CcvpVxmlIntSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1, 3),
    _CcvpVxmlIntSessions_Type()
)
ccvpVxmlIntSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVxmlIntSessions.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlIntSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    ccvpVxmlIntSessions.setDescription("The interval sessions object is an interval metric indicating the total number of sessions being handled by the CVP VXML service during this interval. For each session handled by the VXML service, this object value will be increased by one.")
_CcvpVxmlIntReptEvents_Type = Gauge32
_CcvpVxmlIntReptEvents_Object = MibTableColumn
ccvpVxmlIntReptEvents = _CcvpVxmlIntReptEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1, 4),
    _CcvpVxmlIntReptEvents_Type()
)
ccvpVxmlIntReptEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVxmlIntReptEvents.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlIntReptEvents.setUnits("events")
if mibBuilder.loadTexts:
    ccvpVxmlIntReptEvents.setDescription("The interval reporting events object is an interval metric indicating the number of events sent to the CVP reporting service from the VXML service during this interval. For each reporting event sent to the reporting service, this object value will be increased by one.")
_CcvpVxmlIntIcmLookupReqs_Type = Gauge32
_CcvpVxmlIntIcmLookupReqs_Object = MibTableColumn
ccvpVxmlIntIcmLookupReqs = _CcvpVxmlIntIcmLookupReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1, 5),
    _CcvpVxmlIntIcmLookupReqs_Type()
)
ccvpVxmlIntIcmLookupReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVxmlIntIcmLookupReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlIntIcmLookupReqs.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpVxmlIntIcmLookupReqs.setDescription("The interval ICM lookup requests object is an interval metric indicating the number of requests sent from the VXML service to the ICM during this interval. For each ICM lookup request, whether the request succeeded or failed, this object value will be increased by one.")
_CcvpVxmlIntIcmLookupResp_Type = Gauge32
_CcvpVxmlIntIcmLookupResp_Object = MibTableColumn
ccvpVxmlIntIcmLookupResp = _CcvpVxmlIntIcmLookupResp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1, 6),
    _CcvpVxmlIntIcmLookupResp_Type()
)
ccvpVxmlIntIcmLookupResp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVxmlIntIcmLookupResp.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlIntIcmLookupResp.setUnits("responses")
if mibBuilder.loadTexts:
    ccvpVxmlIntIcmLookupResp.setDescription("The interval ICM lookup responses object is an interval metric indicating the number of responses the ICM service has sent to the VXML service during this interval. For each ICM lookup response, whether the response is a result of a successful or a failed request, this object value will be increased by one. In the case that multiple response messages are sent back to the VXML service to a single request, this object value will increment once per response message from the ICM service.")
_CcvpVxmlIntIcmLookupSuccess_Type = Gauge32
_CcvpVxmlIntIcmLookupSuccess_Object = MibTableColumn
ccvpVxmlIntIcmLookupSuccess = _CcvpVxmlIntIcmLookupSuccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1, 7),
    _CcvpVxmlIntIcmLookupSuccess_Type()
)
ccvpVxmlIntIcmLookupSuccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVxmlIntIcmLookupSuccess.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlIntIcmLookupSuccess.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpVxmlIntIcmLookupSuccess.setDescription("The interval ICM lookup success object is an interval metric indicating the number of requests from the VXML service to the ICM during this interval that were successful. For each ICM lookup request that succeeded, this object value will be increased by one.")
_CcvpVxmlIntIcmLookupFails_Type = Gauge32
_CcvpVxmlIntIcmLookupFails_Object = MibTableColumn
ccvpVxmlIntIcmLookupFails = _CcvpVxmlIntIcmLookupFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1, 8),
    _CcvpVxmlIntIcmLookupFails_Type()
)
ccvpVxmlIntIcmLookupFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVxmlIntIcmLookupFails.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlIntIcmLookupFails.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpVxmlIntIcmLookupFails.setDescription("The interval ICM lookup fails object is an interval metric indicating the number of requests from the VXML service to the ICM that failed during this interval. For each ICM lookup request that failed, this object value will be increased by one. This object value will be incremented in the case where an ICM failed message was received or in the case where the VXML service generated the failed message.")
_CcvpVxmlAggSessions_Type = Counter64
_CcvpVxmlAggSessions_Object = MibTableColumn
ccvpVxmlAggSessions = _CcvpVxmlAggSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1, 9),
    _CcvpVxmlAggSessions_Type()
)
ccvpVxmlAggSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVxmlAggSessions.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlAggSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    ccvpVxmlAggSessions.setDescription("The aggregate sessions object is a metric indicating the total number of sessions handled by the CVP VXML service since startup. For each session handled by the VXML service, this object value will be increased by one.")
_CcvpVxmlAggReptEvents_Type = Counter64
_CcvpVxmlAggReptEvents_Object = MibTableColumn
ccvpVxmlAggReptEvents = _CcvpVxmlAggReptEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1, 10),
    _CcvpVxmlAggReptEvents_Type()
)
ccvpVxmlAggReptEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVxmlAggReptEvents.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlAggReptEvents.setUnits("events")
if mibBuilder.loadTexts:
    ccvpVxmlAggReptEvents.setDescription("The aggregate reporting events object is a metric indicating the total reporting events sent from the VXML service since startup. For each reporting event sent to the reporting service, this object value will be increased by one.")
_CcvpVxmlAggIcmLookupReqs_Type = Counter64
_CcvpVxmlAggIcmLookupReqs_Object = MibTableColumn
ccvpVxmlAggIcmLookupReqs = _CcvpVxmlAggIcmLookupReqs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1, 11),
    _CcvpVxmlAggIcmLookupReqs_Type()
)
ccvpVxmlAggIcmLookupReqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVxmlAggIcmLookupReqs.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlAggIcmLookupReqs.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpVxmlAggIcmLookupReqs.setDescription("The aggregate ICM lookup requests object is a metric indicating the total number of requests from the VXML service to the ICM since startup. For each ICM lookup request, whether the request succeeded or failed, this object value will be increased by one.")
_CcvpVxmlAggIcmLookupResp_Type = Counter64
_CcvpVxmlAggIcmLookupResp_Object = MibTableColumn
ccvpVxmlAggIcmLookupResp = _CcvpVxmlAggIcmLookupResp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1, 12),
    _CcvpVxmlAggIcmLookupResp_Type()
)
ccvpVxmlAggIcmLookupResp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVxmlAggIcmLookupResp.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlAggIcmLookupResp.setUnits("responses")
if mibBuilder.loadTexts:
    ccvpVxmlAggIcmLookupResp.setDescription("The aggregate ICM lookup responses object is a metric indicating the total number of responses the ICM service has sent to the VXML service since startup. For each ICM lookup response, whether the response is to a successful or failed request, this metric will be increased by one. In the case where multiple response messages are sent back to the VXML service for a single request, this object value will increment once per response message from the ICM service.")
_CcvpVxmlAggIcmLookupSuccess_Type = Counter64
_CcvpVxmlAggIcmLookupSuccess_Object = MibTableColumn
ccvpVxmlAggIcmLookupSuccess = _CcvpVxmlAggIcmLookupSuccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1, 13),
    _CcvpVxmlAggIcmLookupSuccess_Type()
)
ccvpVxmlAggIcmLookupSuccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVxmlAggIcmLookupSuccess.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlAggIcmLookupSuccess.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpVxmlAggIcmLookupSuccess.setDescription("The aggregate ICM lookup success object is a metric indicating the total number of requests from the VXML service to the ICM since startup. For each ICM lookup request that succeeded, this object value will be increased by one.")
_CcvpVxmlAggIcmLookupFails_Type = Counter64
_CcvpVxmlAggIcmLookupFails_Object = MibTableColumn
ccvpVxmlAggIcmLookupFails = _CcvpVxmlAggIcmLookupFails_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 6, 6, 1, 14),
    _CcvpVxmlAggIcmLookupFails_Type()
)
ccvpVxmlAggIcmLookupFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccvpVxmlAggIcmLookupFails.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlAggIcmLookupFails.setUnits("requests")
if mibBuilder.loadTexts:
    ccvpVxmlAggIcmLookupFails.setDescription("The aggregate ICM lookup failures object is a metric indicating the total number of failed requests from the VXML service to the ICM since startup. For each ICM lookup request that failed, this object value will be increased by one. This object value will be incremented in the case where an ICM failed message was received or in the case where VXML service generates a failed message.")
_CcvpNotificationInfo_ObjectIdentity = ObjectIdentity
ccvpNotificationInfo = _CcvpNotificationInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 7)
)
_CcvpEventMessageId_Type = Unsigned32
_CcvpEventMessageId_Object = MibScalar
ccvpEventMessageId = _CcvpEventMessageId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 7, 1),
    _CcvpEventMessageId_Type()
)
ccvpEventMessageId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccvpEventMessageId.setStatus("current")
if mibBuilder.loadTexts:
    ccvpEventMessageId.setDescription("The event message ID is the unique notification message identifier (value) that was assigned by the Customer Voice Portal (CVP) application. This identifier is unique for each different notification but consistent for each instance of the same notification.")
_CcvpEventHostName_Type = SnmpAdminString
_CcvpEventHostName_Object = MibScalar
ccvpEventHostName = _CcvpEventHostName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 7, 2),
    _CcvpEventHostName_Type()
)
ccvpEventHostName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccvpEventHostName.setStatus("current")
if mibBuilder.loadTexts:
    ccvpEventHostName.setDescription("The event host name object specifies the host name or the fully qualified domain name of the Customer Voice Portal server from which this event originated.")
_CcvpEventAppName_Type = SnmpAdminString
_CcvpEventAppName_Object = MibScalar
ccvpEventAppName = _CcvpEventAppName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 7, 3),
    _CcvpEventAppName_Type()
)
ccvpEventAppName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccvpEventAppName.setStatus("current")
if mibBuilder.loadTexts:
    ccvpEventAppName.setDescription("The event application name object specifies the service- specific name of the Customer Voice Portal functional service that generated this notification. This name will vary, both in content and in format, based on the service that generated the notification. For example, the name for a SIP service may be 'CVP_SIP_SS' while the voice XML service name map be 'CVP_VXML_SS'. By convention, the CVP application version number shall appear in the application name as well, thus the SIP service application name for CVP version 4.0 will be 'CVP_4_0_SIP'.")
_CcvpEventMessageName_Type = SnmpAdminString
_CcvpEventMessageName_Object = MibScalar
ccvpEventMessageName = _CcvpEventMessageName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 7, 4),
    _CcvpEventMessageName_Type()
)
ccvpEventMessageName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccvpEventMessageName.setStatus("current")
if mibBuilder.loadTexts:
    ccvpEventMessageName.setDescription("The event message name object specifies the service- specific name of the Customer Voice Portal (CVP) service notification message. This name will vary, both in content and in format, based on the event itself. The object value is used to group and correlate similar notifications.")


class _CcvpEventState_Type(Integer32):
    """Custom type ccvpEventState based on Integer32"""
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


_CcvpEventState_Type.__name__ = "Integer32"
_CcvpEventState_Object = MibScalar
ccvpEventState = _CcvpEventState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 7, 5),
    _CcvpEventState_Type()
)
ccvpEventState.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccvpEventState.setStatus("current")
if mibBuilder.loadTexts:
    ccvpEventState.setDescription("The event state object identifies the state (not to be confused with severity) of the notification and potentially the current state of the functional component that generated the notification. The possible states are: 'raise': A raise state identifies a notification received as a result of a health-impacting condition, such as a process failure. A subsequent clear state notification will follow when the error condition is resolved. 'clear': The clear state indicates that the condition which generated a previous raise notification has been resolved.")


class _CcvpEventSeverity_Type(Integer32):
    """Custom type ccvpEventSeverity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("emergency", 0),
          ("alert", 1),
          ("critical", 2),
          ("error", 3),
          ("warning", 4),
          ("notice", 5),
          ("informational", 6),
          ("debug", 7))
    )


_CcvpEventSeverity_Type.__name__ = "Integer32"
_CcvpEventSeverity_Object = MibScalar
ccvpEventSeverity = _CcvpEventSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 7, 6),
    _CcvpEventSeverity_Type()
)
ccvpEventSeverity.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccvpEventSeverity.setStatus("current")
if mibBuilder.loadTexts:
    ccvpEventSeverity.setDescription("The event severity object indicates the severity level of this notification. The severity levels are: 'emergency': The notification indicates that a devastating failure has occurred; the system or service is unusable. Immediate operator intervention is required. 'alert': The notification indicates that a devastating failure is imminent that will render the system unusable. Immediate operator attention is necessary. 'critical': The notification indicates that a service impacting failure is likely to occur soon; an error has occurred that was not appropriately handled by the system. Operator attention is needed as soon as possible. 'error': The notification contains important operational state information and may indicate that the system has experienced a temporary impairment or an error that was appropriately handled by the system. An operator should review the notification soon to determine if action is needed. 'warning': The notification contains important operational state information that may be a precursor to an error occurrence. An operator should review the notification soon to determine if action is needed. 'notice': The notification contains health or operational state information that may be pertinent to the health of the system but does not require the attention of the administrator at this time. 'informational': The notification contains interesting system-level information that is valuable to an administrator, however, the event itself does not indicate a failure or impairment condition. 'debug': The notification provides supplemental information that may be beneficial toward diagnosing or resolving a problem but does not in itself provide operational health status.")
_CcvpEventTimestamp_Type = DateAndTime
_CcvpEventTimestamp_Object = MibScalar
ccvpEventTimestamp = _CcvpEventTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 7, 7),
    _CcvpEventTimestamp_Type()
)
ccvpEventTimestamp.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccvpEventTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    ccvpEventTimestamp.setDescription("The event time stamp object specifies the date and time that the notification was generated on the originating device.")
_CcvpEventText_Type = SnmpAdminString
_CcvpEventText_Object = MibScalar
ccvpEventText = _CcvpEventText_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 1, 7, 8),
    _CcvpEventText_Type()
)
ccvpEventText.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ccvpEventText.setStatus("current")
if mibBuilder.loadTexts:
    ccvpEventText.setDescription("The event text is the full text of the notification. This text includes a description of the event that was generated, component state information and potentially a brief description of administrative action that may be necessary to correct the condition that caused the event to occur.")
_CiscoCvpMIBConform_ObjectIdentity = ObjectIdentity
ciscoCvpMIBConform = _CiscoCvpMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2)
)
_CiscoCvpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCvpMIBCompliances = _CiscoCvpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 1)
)
_CiscoCvpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCvpMIBGroups = _CiscoCvpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2)
)

# Managed Objects groups

ccvpGeneralInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 1)
)
ccvpGeneralInfoGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpServerName"),
        ("CISCO-CVP-MIB", "ccvpDescription"),
        ("CISCO-CVP-MIB", "ccvpVersion"),
        ("CISCO-CVP-MIB", "ccvpStartTime"),
        ("CISCO-CVP-MIB", "ccvpTimeZoneName"),
        ("CISCO-CVP-MIB", "ccvpTimeZoneOffsetHours"),
        ("CISCO-CVP-MIB", "ccvpTimeZoneOffsetMinutes"),
        ("CISCO-CVP-MIB", "ccvpOpsConsoleURL"),
        ("CISCO-CVP-MIB", "ccvpSupportToolsURL"),
        ("CISCO-CVP-MIB", "ccvpEnableNotifications"))
)
if mibBuilder.loadTexts:
    ccvpGeneralInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpGeneralInfoGroup.setDescription("The general info group defines the general Customer Voice Portal information objects. All application servers will populate these objects.")

ccvpLicensingInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 2)
)
ccvpLicensingInfoGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpLicRtPortsAvail"),
        ("CISCO-CVP-MIB", "ccvpLicRtPortsInUse"),
        ("CISCO-CVP-MIB", "ccvpLicRtPortState"),
        ("CISCO-CVP-MIB", "ccvpLicIntLastUpdate"),
        ("CISCO-CVP-MIB", "ccvpLicIntPeriod"),
        ("CISCO-CVP-MIB", "ccvpLicIntPortReqs"),
        ("CISCO-CVP-MIB", "ccvpLicIntAvgPortReqs"),
        ("CISCO-CVP-MIB", "ccvpLicIntMaxPortsInUse"),
        ("CISCO-CVP-MIB", "ccvpLicIntPortReqsDenied"),
        ("CISCO-CVP-MIB", "ccvpLicAggPortReqs"),
        ("CISCO-CVP-MIB", "ccvpLicAggAvgPortReqs"),
        ("CISCO-CVP-MIB", "ccvpLicAggMaxPortsInUse"),
        ("CISCO-CVP-MIB", "ccvpLicAggPortReqsDenied"),
        ("CISCO-CVP-MIB", "ccvpLicPortUsageWarning"),
        ("CISCO-CVP-MIB", "ccvpLicPortUsageCritical"))
)
if mibBuilder.loadTexts:
    ccvpLicensingInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpLicensingInfoGroup.setDescription("The licensing information group defines the set of statistic objects for the Customer Voice Portal port licensing system. All application servers will populate these objects.")

ccvpThreadPoolInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 3)
)
ccvpThreadPoolInfoGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpTPoolRtIdleThreads"),
        ("CISCO-CVP-MIB", "ccvpTPoolRtRunningThreads"),
        ("CISCO-CVP-MIB", "ccvpTPoolRtCoreThreads"),
        ("CISCO-CVP-MIB", "ccvpTPoolRtMaxThreadsAvail"),
        ("CISCO-CVP-MIB", "ccvpTPoolRtMaxThreadsUsed"))
)
if mibBuilder.loadTexts:
    ccvpThreadPoolInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpThreadPoolInfoGroup.setDescription("The thread pool information group defines the set of statistic objects for the Customer Voice Portal thread pools. All application servers will populate these objects.")

ccvpJvmInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 4)
)
ccvpJvmInfoGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpJvmRtMaxMemUsed"),
        ("CISCO-CVP-MIB", "ccvpJvmRtCurrMemUsed"),
        ("CISCO-CVP-MIB", "ccvpJvmRtMaxMemAvail"),
        ("CISCO-CVP-MIB", "ccvpJvmRtCurrMemAvail"),
        ("CISCO-CVP-MIB", "ccvpJvmRtCurrThreadsInUse"),
        ("CISCO-CVP-MIB", "ccvpJvmRtMaxThreadsUsed"),
        ("CISCO-CVP-MIB", "ccvpJvmRtUpTime"))
)
if mibBuilder.loadTexts:
    ccvpJvmInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpJvmInfoGroup.setDescription("The Java virtual machine (JVM) information group defines the set of statistic objects for the Customer Voice Portal JVM. All application servers will populate these objects.")

ccvpServiceTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 5)
)
ccvpServiceTableGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpServiceType"),
        ("CISCO-CVP-MIB", "ccvpServiceName"),
        ("CISCO-CVP-MIB", "ccvpServiceStatus"),
        ("CISCO-CVP-MIB", "ccvpServiceIntLastUpdate"),
        ("CISCO-CVP-MIB", "ccvpServiceIntPeriod"))
)
if mibBuilder.loadTexts:
    ccvpServiceTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpServiceTableGroup.setDescription("The service table group defines the enterprise contact center application functional component table objects.")

ccvpSipTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 6)
)
ccvpSipTableGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpSipRtActiveCalls"),
        ("CISCO-CVP-MIB", "ccvpSipRtTotalCallLegs"),
        ("CISCO-CVP-MIB", "ccvpSipIntNewCalls"),
        ("CISCO-CVP-MIB", "ccvpSipIntConnectsRcv"),
        ("CISCO-CVP-MIB", "ccvpSipIntAvgLatency1"),
        ("CISCO-CVP-MIB", "ccvpSipIntAvgLatency2"),
        ("CISCO-CVP-MIB", "ccvpSipIntFailedXferPre"),
        ("CISCO-CVP-MIB", "ccvpSipIntFailedXferPost"),
        ("CISCO-CVP-MIB", "ccvpSipAggNewCalls"),
        ("CISCO-CVP-MIB", "ccvpSipAggConnectsRcv"),
        ("CISCO-CVP-MIB", "ccvpSipAggAvgLatency1"),
        ("CISCO-CVP-MIB", "ccvpSipAggAvgLatency2"),
        ("CISCO-CVP-MIB", "ccvpSipAggFailedXferPre"),
        ("CISCO-CVP-MIB", "ccvpSipAggFailedXferPost"),
        ("CISCO-CVP-MIB", "ccvpSipIntPostCallAnswered"),
        ("CISCO-CVP-MIB", "ccvpSipIntWhisperAnswered"),
        ("CISCO-CVP-MIB", "ccvpSipIntWhisperFailed"),
        ("CISCO-CVP-MIB", "ccvpSipIntGreetingAnswered"),
        ("CISCO-CVP-MIB", "ccvpSipIntGreetingFailed"))
)
if mibBuilder.loadTexts:
    ccvpSipTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipTableGroup.setDescription("The SIP service table group defines the customer voice portal SIP service table objects.")

ccvpH323TableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 7)
)
ccvpH323TableGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpH323RtCallsInProgress"),
        ("CISCO-CVP-MIB", "ccvpH323RtMemoryInUse"),
        ("CISCO-CVP-MIB", "ccvpH323IntArrivalRate"),
        ("CISCO-CVP-MIB", "ccvpH323IntTransferRate"),
        ("CISCO-CVP-MIB", "ccvpH323IntMaxNewCallLatency"),
        ("CISCO-CVP-MIB", "ccvpH323IntAvgNewCallLatency"),
        ("CISCO-CVP-MIB", "ccvpH323IntMaxXferToAlert"),
        ("CISCO-CVP-MIB", "ccvpH323IntAvgXferToAlert"),
        ("CISCO-CVP-MIB", "ccvpH323IntMaxXferToAnswer"),
        ("CISCO-CVP-MIB", "ccvpH323IntAvgXferToAnswer"),
        ("CISCO-CVP-MIB", "ccvpH323IntNewCalls"),
        ("CISCO-CVP-MIB", "ccvpH323IntTransferred"),
        ("CISCO-CVP-MIB", "ccvpH323IntRedirected"),
        ("CISCO-CVP-MIB", "ccvpH323IntNotTransferred"),
        ("CISCO-CVP-MIB", "ccvpH323IntPromptsNotFound"),
        ("CISCO-CVP-MIB", "ccvpH323IntCriticalMedia"),
        ("CISCO-CVP-MIB", "ccvpH323IntCallsFinished"),
        ("CISCO-CVP-MIB", "ccvpH323IntMaxCpuUsage"),
        ("CISCO-CVP-MIB", "ccvpH323IntAvgCpuUsage"))
)
if mibBuilder.loadTexts:
    ccvpH323TableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpH323TableGroup.setDescription("The CVP H.323 service table group defines the Customer Voice Portal H.323 service table objects.")

ccvpIvrTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 8)
)
ccvpIvrTableGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpIvrRtActiveCalls"),
        ("CISCO-CVP-MIB", "ccvpIvrRtActiveHttpReqs"),
        ("CISCO-CVP-MIB", "ccvpIvrIntNewCalls"),
        ("CISCO-CVP-MIB", "ccvpIvrIntMaxActiveCalls"),
        ("CISCO-CVP-MIB", "ccvpIvrIntCallsFinished"),
        ("CISCO-CVP-MIB", "ccvpIvrIntAvgCallLatency"),
        ("CISCO-CVP-MIB", "ccvpIvrIntMaxCallLatency"),
        ("CISCO-CVP-MIB", "ccvpIvrIntMinCallLatency"),
        ("CISCO-CVP-MIB", "ccvpIvrIntHttpReqs"),
        ("CISCO-CVP-MIB", "ccvpIvrIntMaxActiveHttpReqs"),
        ("CISCO-CVP-MIB", "ccvpIvrIntMaxHttpReqRate"),
        ("CISCO-CVP-MIB", "ccvpIvrIntAvgHttpReqRate"),
        ("CISCO-CVP-MIB", "ccvpIvrAggNewCalls"),
        ("CISCO-CVP-MIB", "ccvpIvrAggMaxActiveCalls"),
        ("CISCO-CVP-MIB", "ccvpIvrAggHttpReqs"),
        ("CISCO-CVP-MIB", "ccvpIvrAggMaxHttpReqs"))
)
if mibBuilder.loadTexts:
    ccvpIvrTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrTableGroup.setDescription("The IVR service table group defines the customer voice portal interactive voice response service table objects.")

ccvpIcmTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 9)
)
ccvpIcmTableGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpIcmRtActiveCalls"),
        ("CISCO-CVP-MIB", "ccvpIcmRtActiveSIPCallLegs"),
        ("CISCO-CVP-MIB", "ccvpIcmRtActiveH323CallLegs"),
        ("CISCO-CVP-MIB", "ccvpIcmRtActiveVRUCallLegs"),
        ("CISCO-CVP-MIB", "ccvpIcmRtActiveICMLookupReqs"),
        ("CISCO-CVP-MIB", "ccvpIcmIntNewCalls"),
        ("CISCO-CVP-MIB", "ccvpIcmIntSipCallLegs"),
        ("CISCO-CVP-MIB", "ccvpIcmIntH323CallLegs"),
        ("CISCO-CVP-MIB", "ccvpIcmIntVruCallLegs"),
        ("CISCO-CVP-MIB", "ccvpIcmIntIcmLookupReqs"),
        ("CISCO-CVP-MIB", "ccvpIcmAggCalls"),
        ("CISCO-CVP-MIB", "ccvpIcmAggSipCallLegs"),
        ("CISCO-CVP-MIB", "ccvpIcmAggH323CallLegs"),
        ("CISCO-CVP-MIB", "ccvpIcmAggVruCallLegs"),
        ("CISCO-CVP-MIB", "ccvpIcmAggIcmLookupReqs"))
)
if mibBuilder.loadTexts:
    ccvpIcmTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmTableGroup.setDescription("The ICM table group defines the Customer Voice Portal Intelligent Contact Management interface table objects.")

ccvpReptTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 10)
)
ccvpReptTableGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpReptIntVxmlEvents"),
        ("CISCO-CVP-MIB", "ccvpReptIntSipEvents"),
        ("CISCO-CVP-MIB", "ccvpReptIntIvrEvents"),
        ("CISCO-CVP-MIB", "ccvpReptIntDatabaseWrites"),
        ("CISCO-CVP-MIB", "ccvpReptAggVxmlEvents"),
        ("CISCO-CVP-MIB", "ccvpReptAggSipEvents"),
        ("CISCO-CVP-MIB", "ccvpReptAggIvrEvents"),
        ("CISCO-CVP-MIB", "ccvpReptAggDatabaseWrites"))
)
if mibBuilder.loadTexts:
    ccvpReptTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpReptTableGroup.setDescription("The reporting service table group defines the Customer Voice Portal reporting service table objects.")

ccvpVxmlTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 11)
)
ccvpVxmlTableGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpVxmlRtActiveSessions"),
        ("CISCO-CVP-MIB", "ccvpVxmlRtActiveIcmLookups"),
        ("CISCO-CVP-MIB", "ccvpVxmlIntSessions"),
        ("CISCO-CVP-MIB", "ccvpVxmlIntReptEvents"),
        ("CISCO-CVP-MIB", "ccvpVxmlIntIcmLookupReqs"),
        ("CISCO-CVP-MIB", "ccvpVxmlIntIcmLookupResp"),
        ("CISCO-CVP-MIB", "ccvpVxmlIntIcmLookupSuccess"),
        ("CISCO-CVP-MIB", "ccvpVxmlIntIcmLookupFails"),
        ("CISCO-CVP-MIB", "ccvpVxmlAggSessions"),
        ("CISCO-CVP-MIB", "ccvpVxmlAggReptEvents"),
        ("CISCO-CVP-MIB", "ccvpVxmlAggIcmLookupReqs"),
        ("CISCO-CVP-MIB", "ccvpVxmlAggIcmLookupResp"),
        ("CISCO-CVP-MIB", "ccvpVxmlAggIcmLookupSuccess"),
        ("CISCO-CVP-MIB", "ccvpVxmlAggIcmLookupFails"))
)
if mibBuilder.loadTexts:
    ccvpVxmlTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpVxmlTableGroup.setDescription("The voice XML service table group defines the Customer Voice Portal voice XML table objects.")

ccvpCvpNotificationInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 12)
)
ccvpCvpNotificationInfoGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpEventMessageId"),
        ("CISCO-CVP-MIB", "ccvpEventHostName"),
        ("CISCO-CVP-MIB", "ccvpEventAppName"),
        ("CISCO-CVP-MIB", "ccvpEventMessageName"),
        ("CISCO-CVP-MIB", "ccvpEventState"),
        ("CISCO-CVP-MIB", "ccvpEventSeverity"),
        ("CISCO-CVP-MIB", "ccvpEventTimestamp"),
        ("CISCO-CVP-MIB", "ccvpEventText"))
)
if mibBuilder.loadTexts:
    ccvpCvpNotificationInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpCvpNotificationInfoGroup.setDescription("The CVP notification info group defines the Customer Voice Portal notification objects.")

ccvpSipVideoTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 14)
)
ccvpSipVideoTableGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpSipRtBasicVideoOffered"),
        ("CISCO-CVP-MIB", "ccvpSipRtBasicVideoAnswered"),
        ("CISCO-CVP-MIB", "ccvpSipIntBasicVideoOffered"),
        ("CISCO-CVP-MIB", "ccvpSipIntBasicVideoAnswered"),
        ("CISCO-CVP-MIB", "ccvpSipAggBasicVideoOffered"),
        ("CISCO-CVP-MIB", "ccvpSipAggBasicVideoAnswered"))
)
if mibBuilder.loadTexts:
    ccvpSipVideoTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpSipVideoTableGroup.setDescription("The SIP service table group defines the customer voice portal SIP service table objects.")

ccvpIvrVideoTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 15)
)
ccvpIvrVideoTableGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpIvrRtFullVideoCalls"),
        ("CISCO-CVP-MIB", "ccvpIvrIntFullVideoCalls"),
        ("CISCO-CVP-MIB", "ccvpIvrAggFullVideoCalls"),
        ("CISCO-CVP-MIB", "ccvpIvrIntMaxFullVideoCalls"),
        ("CISCO-CVP-MIB", "ccvpIvrAggMaxFullVideoCalls"),
        ("CISCO-CVP-MIB", "ccvpIvrAggAgentPushedVideo"),
        ("CISCO-CVP-MIB", "ccvpIvrAggAgentInitiatedRecordings"),
        ("CISCO-CVP-MIB", "ccvpIvrAggAgentVCRControlInvocations"))
)
if mibBuilder.loadTexts:
    ccvpIvrVideoTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIvrVideoTableGroup.setDescription("The IVR service table group defines the customer voice portal interactive voice response service table objects.")

ccvpIcmVideoTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 16)
)
ccvpIcmVideoTableGroup.setObjects(
      *(("CISCO-CVP-MIB", "ccvpIcmRtFullVideoCalls"),
        ("CISCO-CVP-MIB", "ccvpIcmRtOfferedBasicVideoCalls"),
        ("CISCO-CVP-MIB", "ccvpIcmRtAcceptedBasicVideoCalls"),
        ("CISCO-CVP-MIB", "ccvpIcmIntFullVideoCalls"),
        ("CISCO-CVP-MIB", "ccvpIcmIntOfferedBasicVideoCalls"),
        ("CISCO-CVP-MIB", "ccvpIcmIntAcceptedBasicVideoCalls"),
        ("CISCO-CVP-MIB", "ccvpIcmAggFullVideoCalls"),
        ("CISCO-CVP-MIB", "ccvpIcmAggOfferedBasicVideoCalls"),
        ("CISCO-CVP-MIB", "ccvpIcmAggAcceptedBasicVideoCalls"))
)
if mibBuilder.loadTexts:
    ccvpIcmVideoTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccvpIcmVideoTableGroup.setDescription("The ICM table group defines the Customer Voice Portal Intelligent Contact Management interface table objects.")


# Notification objects

ccvpCvpEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 0, 1)
)
ccvpCvpEvent.setObjects(
      *(("CISCO-CVP-MIB", "ccvpEventMessageId"),
        ("CISCO-CVP-MIB", "ccvpEventHostName"),
        ("CISCO-CVP-MIB", "ccvpEventAppName"),
        ("CISCO-CVP-MIB", "ccvpEventMessageName"),
        ("CISCO-CVP-MIB", "ccvpEventState"),
        ("CISCO-CVP-MIB", "ccvpEventSeverity"),
        ("CISCO-CVP-MIB", "ccvpEventTimestamp"),
        ("CISCO-CVP-MIB", "ccvpEventText"))
)
if mibBuilder.loadTexts:
    ccvpCvpEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccvpCvpEvent.setDescription("A CVP event is a notification that is sent by a functional service of the Cisco Customer Voice Portal (CVP) self service interactive voice response application.")


# Notifications groups

ccvpCvpEventsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 2, 13)
)
ccvpCvpEventsGroup.setObjects(
    ("CISCO-CVP-MIB", "ccvpCvpEvent")
)
if mibBuilder.loadTexts:
    ccvpCvpEventsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccvpCvpEventsGroup.setDescription("The CVP events group defines the notification types identified in this MIB.")


# Agent capabilities


# Module compliance

ciscoCcvpMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 1, 1)
)
ciscoCcvpMIBComplianceRev1.setObjects(
      *(("CISCO-CVP-MIB", "ccvpGeneralInfoGroup"),
        ("CISCO-CVP-MIB", "ccvpLicensingInfoGroup"),
        ("CISCO-CVP-MIB", "ccvpThreadPoolInfoGroup"),
        ("CISCO-CVP-MIB", "ccvpJvmInfoGroup"),
        ("CISCO-CVP-MIB", "ccvpServiceTableGroup"),
        ("CISCO-CVP-MIB", "ccvpSipTableGroup"),
        ("CISCO-CVP-MIB", "ccvpH323TableGroup"),
        ("CISCO-CVP-MIB", "ccvpIvrTableGroup"),
        ("CISCO-CVP-MIB", "ccvpIcmTableGroup"),
        ("CISCO-CVP-MIB", "ccvpReptTableGroup"),
        ("CISCO-CVP-MIB", "ccvpVxmlTableGroup"),
        ("CISCO-CVP-MIB", "ccvpCvpNotificationInfoGroup"),
        ("CISCO-CVP-MIB", "ccvpCvpEventsGroup"))
)
if mibBuilder.loadTexts:
    ciscoCcvpMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCcvpMIBComplianceRev1.setDescription("This object is the compliance statement for entities which implement the Cisco Customer Voice Portal MIB.")

ciscoCcvpMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 590, 2, 1, 2)
)
ciscoCcvpMIBComplianceRev2.setObjects(
      *(("CISCO-CVP-MIB", "ccvpGeneralInfoGroup"),
        ("CISCO-CVP-MIB", "ccvpLicensingInfoGroup"),
        ("CISCO-CVP-MIB", "ccvpThreadPoolInfoGroup"),
        ("CISCO-CVP-MIB", "ccvpJvmInfoGroup"),
        ("CISCO-CVP-MIB", "ccvpServiceTableGroup"),
        ("CISCO-CVP-MIB", "ccvpSipTableGroup"),
        ("CISCO-CVP-MIB", "ccvpSipVideoTableGroup"),
        ("CISCO-CVP-MIB", "ccvpH323TableGroup"),
        ("CISCO-CVP-MIB", "ccvpIvrTableGroup"),
        ("CISCO-CVP-MIB", "ccvpIvrVideoTableGroup"),
        ("CISCO-CVP-MIB", "ccvpIcmTableGroup"),
        ("CISCO-CVP-MIB", "ccvpIcmVideoTableGroup"),
        ("CISCO-CVP-MIB", "ccvpReptTableGroup"),
        ("CISCO-CVP-MIB", "ccvpVxmlTableGroup"),
        ("CISCO-CVP-MIB", "ccvpCvpNotificationInfoGroup"),
        ("CISCO-CVP-MIB", "ccvpCvpEventsGroup"))
)
if mibBuilder.loadTexts:
    ciscoCcvpMIBComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCcvpMIBComplianceRev2.setDescription("This object is the compliance statement for entities which implement the Cisco Customer Voice Portal MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CVP-MIB",
    **{"CcvpIndex": CcvpIndex,
       "CcvpServiceType": CcvpServiceType,
       "CcvpServiceStatus": CcvpServiceStatus,
       "ciscoCvpMIB": ciscoCvpMIB,
       "ciscoCvpMIBNotifs": ciscoCvpMIBNotifs,
       "ccvpCvpEvent": ccvpCvpEvent,
       "ciscoCvpMIBObjects": ciscoCvpMIBObjects,
       "ccvpGeneralInfo": ccvpGeneralInfo,
       "ccvpServerName": ccvpServerName,
       "ccvpDescription": ccvpDescription,
       "ccvpVersion": ccvpVersion,
       "ccvpStartTime": ccvpStartTime,
       "ccvpTimeZoneName": ccvpTimeZoneName,
       "ccvpTimeZoneOffsetHours": ccvpTimeZoneOffsetHours,
       "ccvpTimeZoneOffsetMinutes": ccvpTimeZoneOffsetMinutes,
       "ccvpOpsConsoleURL": ccvpOpsConsoleURL,
       "ccvpSupportToolsURL": ccvpSupportToolsURL,
       "ccvpEnableNotifications": ccvpEnableNotifications,
       "ccvpLicensingInfo": ccvpLicensingInfo,
       "ccvpLicRtPortsAvail": ccvpLicRtPortsAvail,
       "ccvpLicRtPortsInUse": ccvpLicRtPortsInUse,
       "ccvpLicRtPortState": ccvpLicRtPortState,
       "ccvpLicIntLastUpdate": ccvpLicIntLastUpdate,
       "ccvpLicIntPeriod": ccvpLicIntPeriod,
       "ccvpLicIntPortReqs": ccvpLicIntPortReqs,
       "ccvpLicIntAvgPortReqs": ccvpLicIntAvgPortReqs,
       "ccvpLicIntMaxPortsInUse": ccvpLicIntMaxPortsInUse,
       "ccvpLicIntPortReqsDenied": ccvpLicIntPortReqsDenied,
       "ccvpLicAggPortReqs": ccvpLicAggPortReqs,
       "ccvpLicAggAvgPortReqs": ccvpLicAggAvgPortReqs,
       "ccvpLicAggMaxPortsInUse": ccvpLicAggMaxPortsInUse,
       "ccvpLicAggPortReqsDenied": ccvpLicAggPortReqsDenied,
       "ccvpLicPortUsageWarning": ccvpLicPortUsageWarning,
       "ccvpLicPortUsageCritical": ccvpLicPortUsageCritical,
       "ccvpThreadPoolInfo": ccvpThreadPoolInfo,
       "ccvpTPoolRtIdleThreads": ccvpTPoolRtIdleThreads,
       "ccvpTPoolRtRunningThreads": ccvpTPoolRtRunningThreads,
       "ccvpTPoolRtCoreThreads": ccvpTPoolRtCoreThreads,
       "ccvpTPoolRtMaxThreadsAvail": ccvpTPoolRtMaxThreadsAvail,
       "ccvpTPoolRtMaxThreadsUsed": ccvpTPoolRtMaxThreadsUsed,
       "ccvpJvmInfo": ccvpJvmInfo,
       "ccvpJvmRtMaxMemUsed": ccvpJvmRtMaxMemUsed,
       "ccvpJvmRtCurrMemUsed": ccvpJvmRtCurrMemUsed,
       "ccvpJvmRtMaxMemAvail": ccvpJvmRtMaxMemAvail,
       "ccvpJvmRtCurrMemAvail": ccvpJvmRtCurrMemAvail,
       "ccvpJvmRtCurrThreadsInUse": ccvpJvmRtCurrThreadsInUse,
       "ccvpJvmRtMaxThreadsUsed": ccvpJvmRtMaxThreadsUsed,
       "ccvpJvmRtUpTime": ccvpJvmRtUpTime,
       "ccvpServices": ccvpServices,
       "ccvpServiceTable": ccvpServiceTable,
       "ccvpServiceEntry": ccvpServiceEntry,
       "ccvpServiceIndex": ccvpServiceIndex,
       "ccvpServiceType": ccvpServiceType,
       "ccvpServiceName": ccvpServiceName,
       "ccvpServiceStatus": ccvpServiceStatus,
       "ccvpServiceIntLastUpdate": ccvpServiceIntLastUpdate,
       "ccvpServiceIntPeriod": ccvpServiceIntPeriod,
       "ccvpServiceInfo": ccvpServiceInfo,
       "ccvpSipTable": ccvpSipTable,
       "ccvpSipEntry": ccvpSipEntry,
       "ccvpSipRtActiveCalls": ccvpSipRtActiveCalls,
       "ccvpSipRtTotalCallLegs": ccvpSipRtTotalCallLegs,
       "ccvpSipIntNewCalls": ccvpSipIntNewCalls,
       "ccvpSipIntConnectsRcv": ccvpSipIntConnectsRcv,
       "ccvpSipIntAvgLatency1": ccvpSipIntAvgLatency1,
       "ccvpSipIntAvgLatency2": ccvpSipIntAvgLatency2,
       "ccvpSipIntFailedXferPre": ccvpSipIntFailedXferPre,
       "ccvpSipIntFailedXferPost": ccvpSipIntFailedXferPost,
       "ccvpSipAggNewCalls": ccvpSipAggNewCalls,
       "ccvpSipAggConnectsRcv": ccvpSipAggConnectsRcv,
       "ccvpSipAggAvgLatency1": ccvpSipAggAvgLatency1,
       "ccvpSipAggAvgLatency2": ccvpSipAggAvgLatency2,
       "ccvpSipAggFailedXferPre": ccvpSipAggFailedXferPre,
       "ccvpSipAggFailedXferPost": ccvpSipAggFailedXferPost,
       "ccvpSipRtBasicVideoOffered": ccvpSipRtBasicVideoOffered,
       "ccvpSipRtBasicVideoAnswered": ccvpSipRtBasicVideoAnswered,
       "ccvpSipIntBasicVideoOffered": ccvpSipIntBasicVideoOffered,
       "ccvpSipIntBasicVideoAnswered": ccvpSipIntBasicVideoAnswered,
       "ccvpSipAggBasicVideoOffered": ccvpSipAggBasicVideoOffered,
       "ccvpSipAggBasicVideoAnswered": ccvpSipAggBasicVideoAnswered,
       "ccvpSipIntPostCallAnswered": ccvpSipIntPostCallAnswered,
       "ccvpSipIntWhisperAnswered": ccvpSipIntWhisperAnswered,
       "ccvpSipIntWhisperFailed": ccvpSipIntWhisperFailed,
       "ccvpSipIntGreetingAnswered": ccvpSipIntGreetingAnswered,
       "ccvpSipIntGreetingFailed": ccvpSipIntGreetingFailed,
       "ccvpH323Table": ccvpH323Table,
       "ccvpH323Entry": ccvpH323Entry,
       "ccvpH323RtCallsInProgress": ccvpH323RtCallsInProgress,
       "ccvpH323RtMemoryInUse": ccvpH323RtMemoryInUse,
       "ccvpH323IntArrivalRate": ccvpH323IntArrivalRate,
       "ccvpH323IntTransferRate": ccvpH323IntTransferRate,
       "ccvpH323IntMaxNewCallLatency": ccvpH323IntMaxNewCallLatency,
       "ccvpH323IntAvgNewCallLatency": ccvpH323IntAvgNewCallLatency,
       "ccvpH323IntMaxXferToAlert": ccvpH323IntMaxXferToAlert,
       "ccvpH323IntAvgXferToAlert": ccvpH323IntAvgXferToAlert,
       "ccvpH323IntMaxXferToAnswer": ccvpH323IntMaxXferToAnswer,
       "ccvpH323IntAvgXferToAnswer": ccvpH323IntAvgXferToAnswer,
       "ccvpH323IntNewCalls": ccvpH323IntNewCalls,
       "ccvpH323IntTransferred": ccvpH323IntTransferred,
       "ccvpH323IntRedirected": ccvpH323IntRedirected,
       "ccvpH323IntNotTransferred": ccvpH323IntNotTransferred,
       "ccvpH323IntPromptsNotFound": ccvpH323IntPromptsNotFound,
       "ccvpH323IntCriticalMedia": ccvpH323IntCriticalMedia,
       "ccvpH323IntCallsFinished": ccvpH323IntCallsFinished,
       "ccvpH323IntMaxCpuUsage": ccvpH323IntMaxCpuUsage,
       "ccvpH323IntAvgCpuUsage": ccvpH323IntAvgCpuUsage,
       "ccvpIvrTable": ccvpIvrTable,
       "ccvpIvrEntry": ccvpIvrEntry,
       "ccvpIvrRtActiveCalls": ccvpIvrRtActiveCalls,
       "ccvpIvrRtActiveHttpReqs": ccvpIvrRtActiveHttpReqs,
       "ccvpIvrIntNewCalls": ccvpIvrIntNewCalls,
       "ccvpIvrIntMaxActiveCalls": ccvpIvrIntMaxActiveCalls,
       "ccvpIvrIntCallsFinished": ccvpIvrIntCallsFinished,
       "ccvpIvrIntAvgCallLatency": ccvpIvrIntAvgCallLatency,
       "ccvpIvrIntMaxCallLatency": ccvpIvrIntMaxCallLatency,
       "ccvpIvrIntMinCallLatency": ccvpIvrIntMinCallLatency,
       "ccvpIvrIntHttpReqs": ccvpIvrIntHttpReqs,
       "ccvpIvrIntMaxActiveHttpReqs": ccvpIvrIntMaxActiveHttpReqs,
       "ccvpIvrIntMaxHttpReqRate": ccvpIvrIntMaxHttpReqRate,
       "ccvpIvrIntAvgHttpReqRate": ccvpIvrIntAvgHttpReqRate,
       "ccvpIvrAggNewCalls": ccvpIvrAggNewCalls,
       "ccvpIvrAggMaxActiveCalls": ccvpIvrAggMaxActiveCalls,
       "ccvpIvrAggHttpReqs": ccvpIvrAggHttpReqs,
       "ccvpIvrAggMaxHttpReqs": ccvpIvrAggMaxHttpReqs,
       "ccvpIvrRtFullVideoCalls": ccvpIvrRtFullVideoCalls,
       "ccvpIvrIntFullVideoCalls": ccvpIvrIntFullVideoCalls,
       "ccvpIvrAggFullVideoCalls": ccvpIvrAggFullVideoCalls,
       "ccvpIvrIntMaxFullVideoCalls": ccvpIvrIntMaxFullVideoCalls,
       "ccvpIvrAggMaxFullVideoCalls": ccvpIvrAggMaxFullVideoCalls,
       "ccvpIvrAggAgentPushedVideo": ccvpIvrAggAgentPushedVideo,
       "ccvpIvrAggAgentInitiatedRecordings": ccvpIvrAggAgentInitiatedRecordings,
       "ccvpIvrAggAgentVCRControlInvocations": ccvpIvrAggAgentVCRControlInvocations,
       "ccvpIcmTable": ccvpIcmTable,
       "ccvpIcmEntry": ccvpIcmEntry,
       "ccvpIcmRtActiveCalls": ccvpIcmRtActiveCalls,
       "ccvpIcmRtActiveSIPCallLegs": ccvpIcmRtActiveSIPCallLegs,
       "ccvpIcmRtActiveH323CallLegs": ccvpIcmRtActiveH323CallLegs,
       "ccvpIcmRtActiveVRUCallLegs": ccvpIcmRtActiveVRUCallLegs,
       "ccvpIcmRtActiveICMLookupReqs": ccvpIcmRtActiveICMLookupReqs,
       "ccvpIcmIntNewCalls": ccvpIcmIntNewCalls,
       "ccvpIcmIntSipCallLegs": ccvpIcmIntSipCallLegs,
       "ccvpIcmIntH323CallLegs": ccvpIcmIntH323CallLegs,
       "ccvpIcmIntVruCallLegs": ccvpIcmIntVruCallLegs,
       "ccvpIcmIntIcmLookupReqs": ccvpIcmIntIcmLookupReqs,
       "ccvpIcmAggCalls": ccvpIcmAggCalls,
       "ccvpIcmAggSipCallLegs": ccvpIcmAggSipCallLegs,
       "ccvpIcmAggH323CallLegs": ccvpIcmAggH323CallLegs,
       "ccvpIcmAggVruCallLegs": ccvpIcmAggVruCallLegs,
       "ccvpIcmAggIcmLookupReqs": ccvpIcmAggIcmLookupReqs,
       "ccvpIcmRtFullVideoCalls": ccvpIcmRtFullVideoCalls,
       "ccvpIcmRtOfferedBasicVideoCalls": ccvpIcmRtOfferedBasicVideoCalls,
       "ccvpIcmRtAcceptedBasicVideoCalls": ccvpIcmRtAcceptedBasicVideoCalls,
       "ccvpIcmIntFullVideoCalls": ccvpIcmIntFullVideoCalls,
       "ccvpIcmIntOfferedBasicVideoCalls": ccvpIcmIntOfferedBasicVideoCalls,
       "ccvpIcmIntAcceptedBasicVideoCalls": ccvpIcmIntAcceptedBasicVideoCalls,
       "ccvpIcmAggFullVideoCalls": ccvpIcmAggFullVideoCalls,
       "ccvpIcmAggOfferedBasicVideoCalls": ccvpIcmAggOfferedBasicVideoCalls,
       "ccvpIcmAggAcceptedBasicVideoCalls": ccvpIcmAggAcceptedBasicVideoCalls,
       "ccvpReptTable": ccvpReptTable,
       "ccvpReptEntry": ccvpReptEntry,
       "ccvpReptIntVxmlEvents": ccvpReptIntVxmlEvents,
       "ccvpReptIntSipEvents": ccvpReptIntSipEvents,
       "ccvpReptIntIvrEvents": ccvpReptIntIvrEvents,
       "ccvpReptIntDatabaseWrites": ccvpReptIntDatabaseWrites,
       "ccvpReptAggVxmlEvents": ccvpReptAggVxmlEvents,
       "ccvpReptAggSipEvents": ccvpReptAggSipEvents,
       "ccvpReptAggIvrEvents": ccvpReptAggIvrEvents,
       "ccvpReptAggDatabaseWrites": ccvpReptAggDatabaseWrites,
       "ccvpVxmlTable": ccvpVxmlTable,
       "ccvpVxmlEntry": ccvpVxmlEntry,
       "ccvpVxmlRtActiveSessions": ccvpVxmlRtActiveSessions,
       "ccvpVxmlRtActiveIcmLookups": ccvpVxmlRtActiveIcmLookups,
       "ccvpVxmlIntSessions": ccvpVxmlIntSessions,
       "ccvpVxmlIntReptEvents": ccvpVxmlIntReptEvents,
       "ccvpVxmlIntIcmLookupReqs": ccvpVxmlIntIcmLookupReqs,
       "ccvpVxmlIntIcmLookupResp": ccvpVxmlIntIcmLookupResp,
       "ccvpVxmlIntIcmLookupSuccess": ccvpVxmlIntIcmLookupSuccess,
       "ccvpVxmlIntIcmLookupFails": ccvpVxmlIntIcmLookupFails,
       "ccvpVxmlAggSessions": ccvpVxmlAggSessions,
       "ccvpVxmlAggReptEvents": ccvpVxmlAggReptEvents,
       "ccvpVxmlAggIcmLookupReqs": ccvpVxmlAggIcmLookupReqs,
       "ccvpVxmlAggIcmLookupResp": ccvpVxmlAggIcmLookupResp,
       "ccvpVxmlAggIcmLookupSuccess": ccvpVxmlAggIcmLookupSuccess,
       "ccvpVxmlAggIcmLookupFails": ccvpVxmlAggIcmLookupFails,
       "ccvpNotificationInfo": ccvpNotificationInfo,
       "ccvpEventMessageId": ccvpEventMessageId,
       "ccvpEventHostName": ccvpEventHostName,
       "ccvpEventAppName": ccvpEventAppName,
       "ccvpEventMessageName": ccvpEventMessageName,
       "ccvpEventState": ccvpEventState,
       "ccvpEventSeverity": ccvpEventSeverity,
       "ccvpEventTimestamp": ccvpEventTimestamp,
       "ccvpEventText": ccvpEventText,
       "ciscoCvpMIBConform": ciscoCvpMIBConform,
       "ciscoCvpMIBCompliances": ciscoCvpMIBCompliances,
       "ciscoCcvpMIBComplianceRev1": ciscoCcvpMIBComplianceRev1,
       "ciscoCcvpMIBComplianceRev2": ciscoCcvpMIBComplianceRev2,
       "ciscoCvpMIBGroups": ciscoCvpMIBGroups,
       "ccvpGeneralInfoGroup": ccvpGeneralInfoGroup,
       "ccvpLicensingInfoGroup": ccvpLicensingInfoGroup,
       "ccvpThreadPoolInfoGroup": ccvpThreadPoolInfoGroup,
       "ccvpJvmInfoGroup": ccvpJvmInfoGroup,
       "ccvpServiceTableGroup": ccvpServiceTableGroup,
       "ccvpSipTableGroup": ccvpSipTableGroup,
       "ccvpH323TableGroup": ccvpH323TableGroup,
       "ccvpIvrTableGroup": ccvpIvrTableGroup,
       "ccvpIcmTableGroup": ccvpIcmTableGroup,
       "ccvpReptTableGroup": ccvpReptTableGroup,
       "ccvpVxmlTableGroup": ccvpVxmlTableGroup,
       "ccvpCvpNotificationInfoGroup": ccvpCvpNotificationInfoGroup,
       "ccvpCvpEventsGroup": ccvpCvpEventsGroup,
       "ccvpSipVideoTableGroup": ccvpSipVideoTableGroup,
       "ccvpIvrVideoTableGroup": ccvpIvrVideoTableGroup,
       "ccvpIcmVideoTableGroup": ccvpIcmVideoTableGroup}
)
