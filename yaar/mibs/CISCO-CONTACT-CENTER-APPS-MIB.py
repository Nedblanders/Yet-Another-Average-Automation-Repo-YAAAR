# SNMP MIB module (CISCO-CONTACT-CENTER-APPS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CONTACT-CENTER-APPS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:10:48 2026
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

ciscoCcaMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 473)
)
if mibBuilder.loadTexts:
    ciscoCcaMIB.setRevisions(
        ("2009-05-06 17:00",
         "2005-04-05 17:00")
    )
if mibBuilder.loadTexts:
    ciscoCcaMIB.setLastUpdated("200905061700Z")
if mibBuilder.loadTexts:
    ciscoCcaMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCcaMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: ccbu-serviceability@cisco.com")
if mibBuilder.loadTexts:
    ciscoCcaMIB.setDescription("The Cisco Contact Center Applications (CCCA) Management Information Base (MIB) module defines management instrumentation for applications that deliver enterprise-wide intelligent contact routing, call treatment, network-to- desktop computer telephony integration (CTI), and multi-media (e.g. voice, email, chat) contact management over an IP infrastructure. Cisco enterprise contact center applications are distributed, fault-tolerant, contact routing and management solutions that encompass multiple, dependent host servers. Each host is capable of implementing one or more functions of the application. How many functions a single host is capable of providing is dependent upon capacity and/or performance limitations. However, the architecture supports virtually any combination. The main functional components of Cisco enterprise contact center applications are: 1. Router: The router component provides intelligent routing of inbound contacts, e.g. voice calls, emails, chat sessions, to contact center agents. A subcomponent of the router is the Network Interface Controller (NIC). A NIC, in the context of a Cisco enterprise contact center application, is a gateway to a voice telephony network. (A NIC here should not be confused with a network interface card on a host computer.) A router component can have one or more NIC subcomponents. 2. Logger: The logger component maintains the enterprise contact center solution configuration and real-time data store. 3. Administration and Data Server: The administration and data server provides access to configuration, historical and detailed data, serving one or more reporting clients or data archival or aggregation components. Note that this component was previously known as the Administrator Workstation (AW) (specifically, the Distributor AW). 4. Peripheral Gateway (PG): The PG provides an interface to one or more peripheral devices such as a private branch exchange (PBX), an automatic call distributor (ACD) or a voice response unit (VRU). A subcomponent of the PG is the Peripheral Interface Manager or 'PIM'. A PIM acts as a gateway between the PG and a single PBX or VRU. A PG may have multiple PIMs. 5. Computer Telephony Integration (CTI) Gateway (CG): The CTI gateway is the solution integration point for desktop CTI clients. The CTI client application exposes contact data served by the CG to the agent (via 'screen pops') and allows the agent to control the contact state, e.g. answer/hang-up or transfer voice calls, respond to emails or chat with contacts. 6. CTI Object Server (CTIOS): CTIOS, as compared to the CTI gateway, is a more intelligent and more scalable server for desktop CTI clients and offers a higher-level interface to those client applications. 7. Outbound Option (OO): Outbound Option is an optional, add-on product having two primary runtime components: the Campaign Manager and the Dialer. The Campaign Manager is deployed co-resident with the Logger while the Dialer is deployed co-resident with a Peripheral Gateway. No more than one instance of an Outbound Option component may be installed on a server. Each server of the enterprise contact center solution, regardless of its specific function, implements the contact center applications MIB, however, it only populates those tables that are appropriate for its specific function. Implementing the same MIB on all hosts simplifies the acquisition of management instrumentation from the entire contact center solution. The instrumentation in each table of this MIB provides three types of data: 1) dependent host addresses (for topology building), 2) critical configuration information that uniquely identifies the functional component and, 3) operational status instrumentation. The quantity of entries (i.e. rows) in the tables of this MIB is static while the application is running on the host; rows cannot be added or deleted at runtime by the management station. Glossary of acronyms and terms: ACD Automatic Call Distributor BA Blended Agent (now called Outbound Option) CCE (Cisco Unified) Contact Center Enterprise CCH (Cisco Unified) Contact Center Hosted CG CTI Gateway CICM Customer Intelligent Contact Manager CTI Computer Telephony Integration CTIOS CTI Object Server DMP Device Management Protocol ICM (Cisco Unified) Intelligent Contact Management ICME (Cisco Unified) Intelligent Contact Management Enterprise ICMH (Cisco Unified) Intelligent Contact Management Hosted IPCC (Cisco) IP Contact Center - Old name, replaced by Cisco Unified Contact Center IVR Interactive Voice Response NAM Network Application Manager NIC Network Interface Controller OO Outbound Option PBX Private Branch Exchange PG Peripheral Gateway PIM Peripheral Interface Manager VRU Voice Response Unit duplex A term used herein to indicate that the functional component is fault tolerant. The component is installed on two separate servers (a side A and a side B); one side is active while the other is on hot standby. Should a failure occur on one side, the other side will immediately activate and continue its function with virtually no loss in functionality. instance A collection of enterprise contact center application functional components that encompass a complete solution. simplex A term used herein to indicate that the functional component is not fault tolerant. The component is installed on a single server; if the component fails, the system will then be impaired or entirely non-functional.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CcaIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This syntax is used as the index into a table. A positive value is used to identify a unique entry in the table."


class CcaComponentType(TextualConvention, Integer32):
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
        *(("router", 1),
          ("logger", 2),
          ("distAW", 3),
          ("pg", 4),
          ("cg", 5),
          ("ctios", 6),
          ("campaign", 7),
          ("dialer", 8))
    )

    if mibBuilder.loadTexts:
        description = "This syntax is used to identify the type of enterprise contact center application functional component. 'router': A router provides intelligent routing of inbound contacts to contact center agents. 'logger': The logger maintains the configuration and real- time data store. 'distAW': A distributor AW or administration and data server manages configuration, historical and detail data, serving one or more reporting clients. 'pg': A peripheral gateway provides an interface to one or more peripherals, e.g. a PBX, an ACD or a VRU. 'cg': A CTI gateway is the solution integration point for desktop CTI clients. 'ctios': A CTI object server is an intelligent, scalable server for desktop CTI clients. 'campaign': The Outbound Option Campaign Manager manages an outbound dialing campaign and maintains pertinent data about outbound dialing campaigns. 'dialer': The Outbound Option Dialer places calls during an outbound dialing campaign and determines optimal usage of available telephony ports."


class CcaComponentStatus(TextualConvention, Integer32):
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
        *(("unknown", 1),
          ("disabled", 2),
          ("stopped", 3),
          ("started", 4),
          ("active", 5),
          ("standby", 6),
          ("disconnected", 7),
          ("uninitialized", 8),
          ("notRoutable", 9))
    )

    if mibBuilder.loadTexts:
        description = "This syntax is used to identify the run status of an enterprise contact center application distributed functional component. The value shown is the result of evaluating the current run status of services and processes associated with the functional component. 'unknown': The status of the functional component cannot be determined. 'disabled': The functional component has been explicitly disabled by an administrator. 'stopped': The functional component is stopped. The component may be dysfunctional or impaired. 'started': The functional component has been started. 'active': The functional component has been started, is currently running and, where appropriate, is the active side of a fault tolerant component duplex pair. 'standby': The functional component has been started, is currently running and is the 'hot-standby' side of a fault tolerant duplex pair. 'disconnected': The component is unexpectedly disconnected from a dependent component or service. 'uninitialized': The component has not yet completed its initialization process. 'notRoutable': The component is currently unable to make routing decisions."


class CcaComponentSide(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("sideA", 1),
          ("sideB", 2))
    )

    if mibBuilder.loadTexts:
        description = "The functional components of the enterprise contact center application are fault tolerant. To achieve fault tolerance, two separate, interconnected, dependent hosts (one identified as 'sideA' and the other identified as 'sideB') will implement the functional component; one host will be the 'active' side and the other will be the 'standby' side. The two hosts are considered to be a 'duplex pair' of a functional component. This syntax is used to identify the side (A or B) that this host represents of a duplex pair of an enterprise contact center fault tolerant functional component. That one side is identified as 'sideA' does not imply that the 'A' side is always the primary; at any given time, either side could be the 'active' side. Setting the side identifier is completely arbitrary; the side is designated when installed and configured by the system administrator. When an event occurs that causes a fail-over from one side to the other, the side which was the 'standby' side then becomes the 'active' side while the previously-active side thus becomes the standby side. Most often, when the fail-over occurs, the side which was 'active' initiates a restart and then comes back up as the 'standby' side. The standby side is completely aware of the current status of the enterprise contact center application and is ready to assume functional responsibility immediately when instructed. When a fail-over occurs, there is little, if any, loss of functionality or context. Typically, a system impairment or failure event will cause a fail-over to occur but an administrator can initiate a fail- over by deliberately stopping the active side of a functional component."


class CcaPeripheralType(TextualConvention, Integer32):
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
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              23)
        )
    )
    namedValues = NamedValues(
        *(("aspect", 1),
          ("meridian", 2),
          ("dms100", 3),
          ("g2", 4),
          ("g3", 5),
          ("galaxy", 6),
          ("spectrum", 7),
          ("neax2400", 8),
          ("acp1000", 9),
          ("rolm9005", 10),
          ("siemensHicom", 11),
          ("ericssonMD110", 12),
          ("alcatel", 13),
          ("mediaRouting", 14),
          ("nonVoiceAgent", 15),
          ("symposium", 16),
          ("callManager", 17),
          ("acmiIPCC", 18),
          ("acmiCRS", 19),
          ("vru", 20),
          ("softACD", 21),
          ("systemIPCC", 23))
    )

    if mibBuilder.loadTexts:
        description = "The peripheral type textual convention indicates the type of peripheral device that the enterprise contact center application functional component or subcomponent is associated. The peripheral is typically a private branch exchange (PBX), automatic call distributor (ACD) or a voice response unit (VRU). 'aspect': Aspect Communications CallCenter ACD; Interface via Application Bridge (AB) or Computer Media Integration (CMI) and Real- Time Bridge (RTB). 'meridian': Nortel Meridian 1; interface via MeridianLink SCCS with MLS. 'dms100': Nortel DMS-100, DMS-500/SL-100; interface via CompuCall. 'g2': AT&T G2 ACD with 3B2 CMS. 'g3': Lucent/Avaya Definity; interface via ECS, CVLAN. 'galaxy': Rockwell Galaxy 'spectrum': Rockwell Spectrum; interface via TransactionLink. 'neax2400': NEC NEAX-2400, 7400 and APEX-7600; interface via Infolink/OAI. 'acp1000': Ericsson ACP-1000 switch; interface via ApplicationLink. 'rolm9005': Siemens Rolm-9751 CBX 'siemensHicom': Siemens Hicom 300/E; interface via CSTA CallBridge. 'ericssonMD110': Ericsson MD-110; interface via ApplicationLink CSTA Gateway. 'alcatel': Alcatel A4400; interface via CSTA-2. 'mediaRouting': The ICM/CCE Media Routing PIM provides task routing of non-voice contacts in a mixed- media contact center. 'nonVoiceAgent': The ICM/CCE Non-Voice Agent PIM integrates strickly non-voice agents into the contact center solution. 'symposium': Nortel Symposium; interface via MeridianLink Host Data Exchange (HDX) and Real-Time Data (RTD) interface. 'callManager': Cisco CallManager IP PBX (also known as Cisco Unified Communications Manager); interface via Java Telephony Application Programming Interface (JTAPI). 'acmiIPCC': Advanced Call Management Interface (ACMI) provides the interface to implement a parent/ child IP Contact Center (IPCC) (also known as Cisco Unified Contact Center Enterprise or CCE) relationship whereby the ACMI PIM in a parent IPCC (CCE) system represents a child IPCC (CCE) system as a peripheral. 'acmiCRS': Advanced Call Management Interface (ACMI) provides the interface to implement a parent/ child relationship whereby the ACMI PIM in a parent IPCC (CCE) system represents a child Cisco Customer Response Suite (CRS) (also known as Cisco Unified Contact Center Express or CCX) system as a peripheral. 'vru': A Voice Response Unit peripheral. 'softACD': Cisco SoftACD peripheral interface - this may be either the Agent Reporting Interface (ARI) or the Event Reporting Interface (ERI). 'systemIPCC': Cisco System IP Contact Center (IPCC) (also known as Cisco Unified System Contact Center Enterprise or SCCE) peripheral (typically called the Agent/IVR Controller)."


# MIB Managed Objects in the order of their OIDs

_CiscoCcaMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCcaMIBNotifs = _CiscoCcaMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 0)
)
_CiscoCcaMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCcaMIBObjects = _CiscoCcaMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1)
)
_CccaGeneralInfo_ObjectIdentity = ObjectIdentity
cccaGeneralInfo = _CccaGeneralInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 1)
)
_CccaName_Type = InetAddressDNS
_CccaName_Object = MibScalar
cccaName = _CccaName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 1, 1),
    _CccaName_Type()
)
cccaName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaName.setStatus("current")
if mibBuilder.loadTexts:
    cccaName.setDescription("The name is the fully-qualified domain name of the enterprise contact center application server.")
_CccaDescription_Type = SnmpAdminString
_CccaDescription_Object = MibScalar
cccaDescription = _CccaDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 1, 2),
    _CccaDescription_Type()
)
cccaDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDescription.setStatus("current")
if mibBuilder.loadTexts:
    cccaDescription.setDescription("The description object holds a textual description of the enterprise contact center application installed on this server. This is typically the full name of the application.")
_CccaVersion_Type = SnmpAdminString
_CccaVersion_Object = MibScalar
cccaVersion = _CccaVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 1, 3),
    _CccaVersion_Type()
)
cccaVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaVersion.setStatus("current")
if mibBuilder.loadTexts:
    cccaVersion.setDescription("The version object identifies the version number of the enterprise contact center application software installed on this server.")
_CccaTimeZoneName_Type = SnmpAdminString
_CccaTimeZoneName_Object = MibScalar
cccaTimeZoneName = _CccaTimeZoneName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 1, 4),
    _CccaTimeZoneName_Type()
)
cccaTimeZoneName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaTimeZoneName.setStatus("current")
if mibBuilder.loadTexts:
    cccaTimeZoneName.setDescription("The time zone name object specifies the name of the time zone where the enterprise contact center application server is physically located.")


class _CccaTimeZoneOffsetHours_Type(Integer32):
    """Custom type cccaTimeZoneOffsetHours based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-12, 12),
    )


_CccaTimeZoneOffsetHours_Type.__name__ = "Integer32"
_CccaTimeZoneOffsetHours_Object = MibScalar
cccaTimeZoneOffsetHours = _CccaTimeZoneOffsetHours_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 1, 5),
    _CccaTimeZoneOffsetHours_Type()
)
cccaTimeZoneOffsetHours.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaTimeZoneOffsetHours.setStatus("current")
if mibBuilder.loadTexts:
    cccaTimeZoneOffsetHours.setDescription("The time zone offset hours object represents the number of hours that the local time, in the time zone where the enterprise contact center application server is physically located, differs from Greenwich Mean Time (GMT).")


class _CccaTimeZoneOffsetMinutes_Type(Integer32):
    """Custom type cccaTimeZoneOffsetMinutes based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-59, 59),
    )


_CccaTimeZoneOffsetMinutes_Type.__name__ = "Integer32"
_CccaTimeZoneOffsetMinutes_Object = MibScalar
cccaTimeZoneOffsetMinutes = _CccaTimeZoneOffsetMinutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 1, 6),
    _CccaTimeZoneOffsetMinutes_Type()
)
cccaTimeZoneOffsetMinutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaTimeZoneOffsetMinutes.setStatus("current")
if mibBuilder.loadTexts:
    cccaTimeZoneOffsetMinutes.setDescription("The time zone offset minutes object represents the number of minutes that the local time, in the time zone where the enterprise contact center application server is physically located, differs from Greenwich Mean Time (GMT). This object is combined with cccaTimeZoneOffsetHours object to represent the local time zone's total offset from GMT.")
_CccaSupportToolsURL_Type = CiscoURLString
_CccaSupportToolsURL_Object = MibScalar
cccaSupportToolsURL = _CccaSupportToolsURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 1, 7),
    _CccaSupportToolsURL_Type()
)
cccaSupportToolsURL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaSupportToolsURL.setStatus("current")
if mibBuilder.loadTexts:
    cccaSupportToolsURL.setDescription("The support tools URL object holds the URL for the enterprise contact center application support tools application server. The support tools application server is an optional component of the solution and offers a centralized server for diagnostic and troubleshooting tools. This application server resides on a dedicated server or may be co-resident with a Client Administrator Workstation application component. This object offers a navigation point from the management station (assuming a web interface) whereby a user can quickly access the support tools application server.")
_CccaWebSetupURL_Type = CiscoURLString
_CccaWebSetupURL_Object = MibScalar
cccaWebSetupURL = _CccaWebSetupURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 1, 8),
    _CccaWebSetupURL_Type()
)
cccaWebSetupURL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaWebSetupURL.setStatus("current")
if mibBuilder.loadTexts:
    cccaWebSetupURL.setDescription("The Web setup URL object holds the URL for the enterprise contact center application setup web service. The setup web service is a component of every Cisco Unified ICM and Contact Center Enterprise/Hosted server and allows for an administrator to configure parameters of the contact center application as it relates to the installation of the product itself (not to be confused with provisioning).")
_CccaNotificationsEnabled_Type = TruthValue
_CccaNotificationsEnabled_Object = MibScalar
cccaNotificationsEnabled = _CccaNotificationsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 1, 9),
    _CccaNotificationsEnabled_Type()
)
cccaNotificationsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cccaNotificationsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cccaNotificationsEnabled.setDescription("The notifications enabled object allows a management station to disable, during run time, all outgoing contact center application notifications. This is typically done during a maintenance window where many application components are frequently stopped, reconfigured and restarted, which can generate periodic floods of notifications that are not desireable during that maintenance period. Please note that this setting is persistent even after a restart of the agent; the management station must explicitly reset this object value to 'true' to re-enable outgoing application notifications.")
_CccaComponents_ObjectIdentity = ObjectIdentity
cccaComponents = _CccaComponents_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2)
)
_CccaInstanceTable_Object = MibTable
cccaInstanceTable = _CccaInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cccaInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    cccaInstanceTable.setDescription("The instance table is a list of enterprise contact center application instances. Each instance represents a contact center application solution. A solution includes a collection of interconnected functional components (e.g. a router, a logger and a peripheral gateway), each of which perform a specific, necessary function of the contact center application. A single server is permitted to have multiple functional components of a different type, but also multiple components of the same type, each of which may be part of a different instance. A perfect example of the latter is in a telephony service provider environment where a single server could have ten router components, each assigned to a different 'customer' instance. All ten are concurrently functional but route contacts only within the context of the instance that they are assigned. In this scenario, the instance table would have ten entries. The instance table is not directly dependent upon any other table, however, the other functional component tables are dependent upon the instance table. The instance table index serves as a primary index for all other functional component tables in order to properly relate the functional components to the appropriate instance. The SNMP agent constructs the instance table at startup. Since instances can only be configured while the enterprise contact center application is stopped, instance table entries cannot be added to or deleted from the table nor can object values be modified either by the agent or the management station. All objects in this table are read-only.")
_CccaInstanceEntry_Object = MibTableRow
cccaInstanceEntry = _CccaInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 1, 1)
)
cccaInstanceEntry.setIndexNames(
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceNumber"),
)
if mibBuilder.loadTexts:
    cccaInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cccaInstanceEntry.setDescription("Each instance entry represents a contact center application solution. A solution includes a collection of interconnected functional components, each of which perform a specific, necessary function of the contact center application. At minimum, an instance would include one router component, one logger component and one peripheral gateway component. While each functional component may reside on a separate server, they are identified as being a part of the collective instance by having the same instance name and instance number.")
_CccaInstanceNumber_Type = Unsigned32
_CccaInstanceNumber_Object = MibTableColumn
cccaInstanceNumber = _CccaInstanceNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 1, 1, 1),
    _CccaInstanceNumber_Type()
)
cccaInstanceNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cccaInstanceNumber.setStatus("current")
if mibBuilder.loadTexts:
    cccaInstanceNumber.setDescription("The instance number is a numeric value that uniquely identifies an enterprise contact center application instance. The instance number is a user-defined value configured when the instance is created by the administrator.")
_CccaInstanceName_Type = SnmpAdminString
_CccaInstanceName_Object = MibTableColumn
cccaInstanceName = _CccaInstanceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 1, 1, 2),
    _CccaInstanceName_Type()
)
cccaInstanceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaInstanceName.setStatus("current")
if mibBuilder.loadTexts:
    cccaInstanceName.setDescription("The instance name is the configured textual identification for the enterprise contact center application instance.")
_CccaComponentTable_Object = MibTable
cccaComponentTable = _CccaComponentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cccaComponentTable.setStatus("current")
if mibBuilder.loadTexts:
    cccaComponentTable.setDescription("The component table is a list of enterprise contact center application functional components. A contact center application solution includes a collection of interconnected functional components (e.g. a router, a logger and a peripheral gateway), each of which perform a specific, necessary function of the contact center application. This table enumerates and lists all contact center application functional components installed and configured on this server. A single server is permitted to have multiple functional components of a different type, but also multiple components of the same type. This table has an expansion relationship with the instance table; there will be one or many entries in this table that relate to a single entry in the instance table. The component table is indexed by two different values: the primary index is the instance index; the secondary index is a unique identifier for each functional component. This component index is arbitrarily assigned by the SNMP agent. These same index values are used in the individual component information tables, thus, the individual component information tables have a sparse dependency relationship with this table. The SNMP agent constructs the component table at startup. Since components can only be configured while the enterprise contact center application is stopped, component table entries cannot be added to or deleted from the table. Object values can be modified by the agent but not the management station. All objects in this table are read-only to the management station.")
_CccaComponentEntry_Object = MibTableRow
cccaComponentEntry = _CccaComponentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 2, 1)
)
cccaComponentEntry.setIndexNames(
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceNumber"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentIndex"),
)
if mibBuilder.loadTexts:
    cccaComponentEntry.setStatus("current")
if mibBuilder.loadTexts:
    cccaComponentEntry.setDescription("Each component entry represents a contact center application functional component installed and configured on this server. This table lists these functional components and provides a map to the component resource table.")
_CccaComponentIndex_Type = CcaIndex
_CccaComponentIndex_Object = MibTableColumn
cccaComponentIndex = _CccaComponentIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 2, 1, 1),
    _CccaComponentIndex_Type()
)
cccaComponentIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cccaComponentIndex.setStatus("current")
if mibBuilder.loadTexts:
    cccaComponentIndex.setDescription("The component index is a value that uniquely identifies an entry in the component table. This value is arbitrarily assigned by the SNMP agent.")
_CccaComponentType_Type = CcaComponentType
_CccaComponentType_Object = MibTableColumn
cccaComponentType = _CccaComponentType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 2, 1, 2),
    _CccaComponentType_Type()
)
cccaComponentType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaComponentType.setStatus("current")
if mibBuilder.loadTexts:
    cccaComponentType.setDescription("The component type object identifies the type of enterprise contact center application functional component.")
_CccaComponentName_Type = SnmpAdminString
_CccaComponentName_Object = MibTableColumn
cccaComponentName = _CccaComponentName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 2, 1, 3),
    _CccaComponentName_Type()
)
cccaComponentName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaComponentName.setStatus("current")
if mibBuilder.loadTexts:
    cccaComponentName.setDescription("The component name is a user-intuitive textual name for the enterprise contact center application functional component. Typically, this name is constructed using the component type text, the letter that indicates which side this component represents of a fault tolerant duplex pair and potentially a configured numeric identifier assigned to the component. For example, a router component might be 'RouterB'; a peripheral gateway might be 'PG3A'. Often, this name is used elsewhere (in contact center application tools) to identify this functional component.")
_CccaComponentStatus_Type = CcaComponentStatus
_CccaComponentStatus_Object = MibTableColumn
cccaComponentStatus = _CccaComponentStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 2, 1, 4),
    _CccaComponentStatus_Type()
)
cccaComponentStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaComponentStatus.setStatus("current")
if mibBuilder.loadTexts:
    cccaComponentStatus.setDescription("The component status is the last known status of the enterprise contact center application functional component.")
_CccaComponentElmtTable_Object = MibTable
cccaComponentElmtTable = _CccaComponentElmtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cccaComponentElmtTable.setStatus("current")
if mibBuilder.loadTexts:
    cccaComponentElmtTable.setReference("S. Waldbusser, P. Grillo, Host Resources MIB, RFC-2790, March 2000. C. Krupczak, J. Saperia, Definitions of System-Level Managed Objects for Applications, RFC-2287, February 1998.")
if mibBuilder.loadTexts:
    cccaComponentElmtTable.setDescription("The component element table provides a list of component (operating system) services or processes that are elements of an enterprise contact center application functional component. Each entry identifies a single process that is a necessary element of the functional component. This table also provides a one-to-one mapping of entries to a corresponding entry in IETF standard host and application MIB tables. The HOST-RESOURCES and SYSAPPL MIBs expose tables that provide additional instrumentation for software and applications and for the processes that make up that software or those applications. The HOST-RESOURCES-MIB entries in 'hrSWRunTable' and 'hrSWRunPerfTable' and the SYSAPPL-MIB entries in 'sysApplElmtRunTable' have a one-to-one relationship to entries in the component element table. The entries in these standard MIB tables are solely or partially indexed by the operating system process identifier (ID). The process ID is an integer value that uniquely identifies a single process that is currently running on the host. Entries in the component element table maintain its process ID; this value is used to relate the entry to a corresponding entry in the referenced tables of HOST-RESOURCES-MIB and SYSAPPL-MIB. Entries in these tables of the HOST-RESOURCES and SYSAPPL MIBs expose similar information about each process; in some cases, objects are duplicated. However, while the HOST-RESOURCES-MIB lists processes with no further relationship, the SYSAPPL-MIB relates these same processes to installed software packages and the elements that make up those packages. Entries in the component element table cannot be similarly indexed as the referenced standard MIB tables because, should the process terminate (expectedly or unexpectedly), the entry would need to be removed from the table since its index or process ID is thus unknown. This behavior diminishes the agent's ability to express a component element's current status since the entry no longer exists. However, to relate this table to the referenced standard MIB tables, entries in the component element table maintain the current process ID of the element. This provides the one-to-one relationship that allows the management station to drill down further on each functional component and present instrumentation related to each element of that component from these standard MIB tables. This table has a expansion relationship with the component table; there will be one or many entries in this table that relate to a single entry in the component table. Because the set of elements of a contact center functional component are finite and static, this table is constructed by the SNMP agent at startup; entries cannot be added or deleted at run time. The object values of each element entry may change periodically if the run state of the process changes. The SNMP agent will alter the RunID and Status object values to reflect the correct process ID and run status of that process. All objects in this table are read-only to the management station.")
_CccaComponentElmtEntry_Object = MibTableRow
cccaComponentElmtEntry = _CccaComponentElmtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 3, 1)
)
cccaComponentElmtEntry.setIndexNames(
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceNumber"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentIndex"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentElmtIndex"),
)
if mibBuilder.loadTexts:
    cccaComponentElmtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cccaComponentElmtEntry.setReference("S. Waldbusser, P. Grillo, Host Resources MIB, RFC-2790, March 2000. C. Krupczak, J. Saperia, Definitions of System-Level Managed Objects for Applications, RFC-2287, February 1998.")
if mibBuilder.loadTexts:
    cccaComponentElmtEntry.setDescription("Each entry in the component element identifies a single process that is a necessary element of the enterprise contact center functional component. Each entry in the 'hrSWRunTable' and the 'hrSWRunPerfTable' of the HOST-RESOURCES-MIB as well as the 'sysApplElmtRunTable' of the SYSAPPL-MIB maps to a corresponding entry of the component element table. An entry in this table is an operating system process or service.")


class _CccaComponentElmtIndex_Type(Unsigned32):
    """Custom type cccaComponentElmtIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CccaComponentElmtIndex_Type.__name__ = "Unsigned32"
_CccaComponentElmtIndex_Object = MibTableColumn
cccaComponentElmtIndex = _CccaComponentElmtIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 3, 1, 1),
    _CccaComponentElmtIndex_Type()
)
cccaComponentElmtIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cccaComponentElmtIndex.setStatus("current")
if mibBuilder.loadTexts:
    cccaComponentElmtIndex.setDescription("The component element index is a unique numeric identifier for a system process or service that is a necessary element of an enterprise contact center application functional component. This value is arbitrarily assigned by the SNMP agent.")
_CccaComponentElmtName_Type = SnmpAdminString
_CccaComponentElmtName_Object = MibTableColumn
cccaComponentElmtName = _CccaComponentElmtName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 3, 1, 2),
    _CccaComponentElmtName_Type()
)
cccaComponentElmtName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaComponentElmtName.setStatus("current")
if mibBuilder.loadTexts:
    cccaComponentElmtName.setDescription("The component element name is the textual name of the component element, as known by the contact center application. The component element is an operating system process which is a necessary element of the enterprise contact center application functional component. Most often, this name is the host executable file name, without the file extension.")


class _CccaComponentElmtRunID_Type(Unsigned32):
    """Custom type cccaComponentElmtRunID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CccaComponentElmtRunID_Type.__name__ = "Unsigned32"
_CccaComponentElmtRunID_Object = MibTableColumn
cccaComponentElmtRunID = _CccaComponentElmtRunID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 3, 1, 3),
    _CccaComponentElmtRunID_Type()
)
cccaComponentElmtRunID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaComponentElmtRunID.setStatus("current")
if mibBuilder.loadTexts:
    cccaComponentElmtRunID.setReference("- S. Waldbusser, P. Grillo, Host Resources MIB, RFC-2790, March 2000. - C. Krupczak, J. Saperia, Definitions of System-Level Managed Objects for Applications, RFC-2287, February 1998.")
if mibBuilder.loadTexts:
    cccaComponentElmtRunID.setDescription("The component element run ID is the actual operating system process ID for the process or service that is an element of this enterprise contact center application functional component. The component element run ID maps directly to the 'hrSWRunIndex' value of 'hrSWRunTable' and 'hrSWRunPerfTable' (which augments 'hrSWRunTable') of the HOST-RESOURCES-MIB and the 'sysApplElmtRunIndex' value of 'sysApplElmtRunTable' of the SYSAPPL-MIB. This object value provides the mechanism for a one-to-one relationship between an entry in the referenced tables of these standard MIBs and an entry in the component element table.")
_CccaComponentElmtStatus_Type = CcaComponentStatus
_CccaComponentElmtStatus_Object = MibTableColumn
cccaComponentElmtStatus = _CccaComponentElmtStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 2, 3, 1, 4),
    _CccaComponentElmtStatus_Type()
)
cccaComponentElmtStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaComponentElmtStatus.setStatus("current")
if mibBuilder.loadTexts:
    cccaComponentElmtStatus.setDescription("The component element status is the last known status of a system process or service that is a necessary element of an enterprise contact center application functional component.")
_CccaComponentInfo_ObjectIdentity = ObjectIdentity
cccaComponentInfo = _CccaComponentInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3)
)
_CccaRouterTable_Object = MibTable
cccaRouterTable = _CccaRouterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cccaRouterTable.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterTable.setDescription("The router table lists each enterprise contact center application router component configured on this server. Each entry in the table defines a separate router functional component; a single server is permitted to have multiple router components. The router table has a sparse dependent relationship with the component table. The instance number acts as the primary index for the router table in order to properly relate a router component entry to the appropriate instance entry. The component index acts as the secondary index, relating the entry to the corresponding entry in the component table. The SNMP agent constructs the router table at startup. Since routers can only be configured while the enterprise contact center application is stopped, router table entries cannot be added to or deleted from the table either by the agent or the management station when the application is running. The agent will update router entry objects as their values change when the application is running. All objects in this table are read-only to the management station.")
_CccaRouterEntry_Object = MibTableRow
cccaRouterEntry = _CccaRouterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1)
)
cccaRouterEntry.setIndexNames(
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceNumber"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentIndex"),
)
if mibBuilder.loadTexts:
    cccaRouterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterEntry.setDescription("Each router entry represents an enterprise contact center application router functional component configured on the server. The router component provides intelligent routing of inbound contacts, e.g. voice calls, to contact center agents. The objects in the router entry provide information in three areas: 1) identify which part of the fault tolerant duplex pair this component represents and which server is its duplex pair, 2) provide health instrumentation that indicates the component's status and load and 3) supply a count of NIC subcomponents configured and enabled on this router component.")
_CccaRouterSide_Type = CcaComponentSide
_CccaRouterSide_Object = MibTableColumn
cccaRouterSide = _CccaRouterSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1, 1),
    _CccaRouterSide_Type()
)
cccaRouterSide.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaRouterSide.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterSide.setDescription("The router side indicates which of the duplex pair this entry represents of an enterprise contact center application fault tolerant router functional component. The router side value is either 'A' or 'B'. For simplex configurations, the router side value defaults to 'A'.")
_CccaRouterCallsPerSec_Type = Gauge32
_CccaRouterCallsPerSec_Object = MibTableColumn
cccaRouterCallsPerSec = _CccaRouterCallsPerSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1, 2),
    _CccaRouterCallsPerSec_Type()
)
cccaRouterCallsPerSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaRouterCallsPerSec.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterCallsPerSec.setUnits("calls")
if mibBuilder.loadTexts:
    cccaRouterCallsPerSec.setDescription("The router calls per sec object indicates the current inbound call rate; that is, the calculated number of inbound calls per second.")
_CccaRouterAgentsLoggedOn_Type = Gauge32
_CccaRouterAgentsLoggedOn_Object = MibTableColumn
cccaRouterAgentsLoggedOn = _CccaRouterAgentsLoggedOn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1, 3),
    _CccaRouterAgentsLoggedOn_Type()
)
cccaRouterAgentsLoggedOn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaRouterAgentsLoggedOn.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterAgentsLoggedOn.setUnits("agents")
if mibBuilder.loadTexts:
    cccaRouterAgentsLoggedOn.setDescription("The router agents logged on object represents the number of contact center agents currently managed by the enterprise contact center application. This does not necessarily represent the number of contact center agents that can receive routed calls, but rather the number of agents for which the application is recording statistical information.")
_CccaRouterCallsInProgress_Type = Gauge32
_CccaRouterCallsInProgress_Object = MibTableColumn
cccaRouterCallsInProgress = _CccaRouterCallsInProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1, 4),
    _CccaRouterCallsInProgress_Type()
)
cccaRouterCallsInProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaRouterCallsInProgress.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterCallsInProgress.setUnits("calls")
if mibBuilder.loadTexts:
    cccaRouterCallsInProgress.setDescription("The router calls in progress object indicates the current number of active (voice) calls being managed by the enterprise contact center application. The calls will be in various states of treatment.")
_CccaRouterDuplexPairName_Type = InetAddressDNS
_CccaRouterDuplexPairName_Object = MibTableColumn
cccaRouterDuplexPairName = _CccaRouterDuplexPairName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1, 5),
    _CccaRouterDuplexPairName_Type()
)
cccaRouterDuplexPairName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaRouterDuplexPairName.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterDuplexPairName.setDescription("The router duplex pair name object is the host name of the duplex pair (i.e. the other side) server of an enterprise contact center application fault tolerant router component. If this component is not part of a duplex pair (i.e. simplex), the object value will be the null string.")


class _CccaRouterNicCount_Type(Gauge32):
    """Custom type cccaRouterNicCount based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32),
    )


_CccaRouterNicCount_Type.__name__ = "Gauge32"
_CccaRouterNicCount_Object = MibTableColumn
cccaRouterNicCount = _CccaRouterNicCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1, 6),
    _CccaRouterNicCount_Type()
)
cccaRouterNicCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaRouterNicCount.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterNicCount.setUnits("entries")
if mibBuilder.loadTexts:
    cccaRouterNicCount.setDescription("The router NIC count object is the number of network interface controllers configured and enabled for this enterprise contact center application router functional component. There is an imposed architectural limit of 32 configured NICs per router. This object holds a count of rows in the NIC table (cccaNicTable).")


class _CccaRouterPGsEnabledCount_Type(Gauge32):
    """Custom type cccaRouterPGsEnabledCount based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 250),
    )


_CccaRouterPGsEnabledCount_Type.__name__ = "Gauge32"
_CccaRouterPGsEnabledCount_Object = MibTableColumn
cccaRouterPGsEnabledCount = _CccaRouterPGsEnabledCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1, 7),
    _CccaRouterPGsEnabledCount_Type()
)
cccaRouterPGsEnabledCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaRouterPGsEnabledCount.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterPGsEnabledCount.setUnits("peripherals")
if mibBuilder.loadTexts:
    cccaRouterPGsEnabledCount.setDescription("The router PGs enabled count object holds the number of Peripheral Gateways (PGs) that have been enabled for this router; during normal operation, this is the number of PGs that will connect to this router functional component. The application limits the number of configured PGs to a maximum of 250 per deployment.")
_CccaRouterCallsInQueue_Type = Gauge32
_CccaRouterCallsInQueue_Object = MibTableColumn
cccaRouterCallsInQueue = _CccaRouterCallsInQueue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1, 8),
    _CccaRouterCallsInQueue_Type()
)
cccaRouterCallsInQueue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaRouterCallsInQueue.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterCallsInQueue.setUnits("calls")
if mibBuilder.loadTexts:
    cccaRouterCallsInQueue.setDescription("The router calls in queue object indicates the total number of calls queued in all network Voice Response Units (VRUs), from the router's perspective, including those calls that are in the process of transferring to the VRU for queuing.")
_CccaRouterAppGwEnabled_Type = TruthValue
_CccaRouterAppGwEnabled_Object = MibTableColumn
cccaRouterAppGwEnabled = _CccaRouterAppGwEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1, 9),
    _CccaRouterAppGwEnabled_Type()
)
cccaRouterAppGwEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaRouterAppGwEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterAppGwEnabled.setDescription("The router application gateway enabled object indicates whether an application gateway is configured and a part of this contact center application deployment. An application gateway provides an external interface to business back-end systems that may be used as external input to call scripting logic, or, that logic which controls how a customer call is handled (routed).")
_CccaRouterDBWorkerEnabled_Type = TruthValue
_CccaRouterDBWorkerEnabled_Object = MibTableColumn
cccaRouterDBWorkerEnabled = _CccaRouterDBWorkerEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1, 10),
    _CccaRouterDBWorkerEnabled_Type()
)
cccaRouterDBWorkerEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaRouterDBWorkerEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterDBWorkerEnabled.setDescription("The router database worker enabled object indicates whether a database worker process has been configured and is a part of this contact center application deployment. A database worker provides an interface to an external database from which data may be retrieved and used as input to call scripting logic, or, that logic which controls how a customer call is handled (routed).")
_CccaRouterPublicHighAddr_Type = InetAddressDNS
_CccaRouterPublicHighAddr_Object = MibTableColumn
cccaRouterPublicHighAddr = _CccaRouterPublicHighAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1, 11),
    _CccaRouterPublicHighAddr_Type()
)
cccaRouterPublicHighAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaRouterPublicHighAddr.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterPublicHighAddr.setDescription("The router public high address object holds the address of the local high-priority interface of this router functional component to the public network. The 'public' network interface is exposed outside the realm of the ICM or Contact Center application and is used for the transfer of data between this router and other functional components of the contact center deployment. This interface is reserved for high-priority messages; network prioritization is typically configured for this interface to ensure a level of quality of service.")
_CccaRouterPublicNonHighAddr_Type = InetAddressDNS
_CccaRouterPublicNonHighAddr_Object = MibTableColumn
cccaRouterPublicNonHighAddr = _CccaRouterPublicNonHighAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1, 12),
    _CccaRouterPublicNonHighAddr_Type()
)
cccaRouterPublicNonHighAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaRouterPublicNonHighAddr.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterPublicNonHighAddr.setDescription("The router public non-high address object holds the address of the local interface of this router functional component to the public network that is used for best effort priority messages. The 'public' network interface is exposed outside the realm of the ICM or Contact Center application and is used for the transfer of data between this router and other functional components of the deployment. This interface is used for normal-priority messages.")
_CccaRouterPrivateHighAddr_Type = InetAddressDNS
_CccaRouterPrivateHighAddr_Object = MibTableColumn
cccaRouterPrivateHighAddr = _CccaRouterPrivateHighAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1, 13),
    _CccaRouterPrivateHighAddr_Type()
)
cccaRouterPrivateHighAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaRouterPrivateHighAddr.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterPrivateHighAddr.setDescription("The router private high address object holds the address of the local high-priority interface of this router functional component to the private network. The 'private' network interface is used exclusively by the ICM or Contact Center application for the transfer of synchronization data between duplexed pairs and for the transfer of application data from the router to the logger. This interface is reserved for high-priority messages and as much as 90% of the available network bandwidth is allocated to this interface.")
_CccaRouterPrivateNonHighAddr_Type = InetAddressDNS
_CccaRouterPrivateNonHighAddr_Object = MibTableColumn
cccaRouterPrivateNonHighAddr = _CccaRouterPrivateNonHighAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 1, 1, 14),
    _CccaRouterPrivateNonHighAddr_Type()
)
cccaRouterPrivateNonHighAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaRouterPrivateNonHighAddr.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterPrivateNonHighAddr.setDescription("The router private non-high address object holds the address of the local interface of this router functional component to the private network that is used for best effort priority messages. The 'private' network is used exclusively by the ICM or Contact Center application for the transfer of synchronization data between duplexed pairs and for the transfer of application data from the router to the logger. This interface is used for normal-priority messages.")
_CccaNicTable_Object = MibTable
cccaNicTable = _CccaNicTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cccaNicTable.setStatus("current")
if mibBuilder.loadTexts:
    cccaNicTable.setDescription("The NIC table lists the enterprise contact center application network interface controllers enabled on this router functional component. The NIC table has an expansion dependent relationship with the router table. There may be one or more NIC entries associated with a single router entry. The instance index acts as the primary index and the component index a secondary index. This indexing method ensures that NIC entries are properly related to its parent router and to the appropriate instance. The SNMP agent arbitrarily assigns the NIC index when each NIC table entry is created. The SNMP agent constructs the NIC table at startup. Since NICs can only be configured while the enterprise contact center application is stopped, NIC table entries cannot be added to or deleted from the table either by the agent or the management station when the application is running. The agent will update NIC entry objects as their values change when the application is running. All objects in this table are read-only to the management station.")
_CccaNicEntry_Object = MibTableRow
cccaNicEntry = _CccaNicEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 2, 1)
)
cccaNicEntry.setIndexNames(
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceNumber"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentIndex"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaNicIndex"),
)
if mibBuilder.loadTexts:
    cccaNicEntry.setStatus("current")
if mibBuilder.loadTexts:
    cccaNicEntry.setDescription("Each NIC entry represents an enterprise contact center application network interface controller functional component configured and enabled on the server. The NIC component provides an interface between the enterprise contact center application and a telephony network. The objects in the NIC entry provide the NIC type and the current status of the NIC functional component.")
_CccaNicIndex_Type = CcaIndex
_CccaNicIndex_Object = MibTableColumn
cccaNicIndex = _CccaNicIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 2, 1, 1),
    _CccaNicIndex_Type()
)
cccaNicIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cccaNicIndex.setStatus("current")
if mibBuilder.loadTexts:
    cccaNicIndex.setDescription("The NIC index is a value that uniquely identifies an entry in the network interface controller table. The value of this object is arbitrarily assigned by the SNMP agent.")


class _CccaNicType_Type(Integer32):
    """Custom type cccaNicType based on Integer32"""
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
              15)
        )
    )
    namedValues = NamedValues(
        *(("generic", 1),
          ("att", 2),
          ("aucsINAP", 3),
          ("cain", 4),
          ("crsp", 5),
          ("cwc", 6),
          ("gktmp", 7),
          ("incrp", 8),
          ("mci", 9),
          ("nortel", 10),
          ("ntl", 11),
          ("sprint", 12),
          ("ss7in", 13),
          ("stentor", 14),
          ("timINAP", 15))
    )


_CccaNicType_Type.__name__ = "Integer32"
_CccaNicType_Object = MibTableColumn
cccaNicType = _CccaNicType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 2, 1, 2),
    _CccaNicType_Type()
)
cccaNicType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaNicType.setStatus("current")
if mibBuilder.loadTexts:
    cccaNicType.setDescription("The Network Interface Controller (NIC) type indicates which telephony network that this NIC functional component provides an interface. The possible options are: 'generic': Generic NIC (typically only used for testing) 'att': AT&T NIC 'aucsINAP': AT&T Unisource Capability Set Intelligent Network Application Protocol NIC 'cain': Nortel Carrier Advanced Intelligent Network NIC 'crsp': Call Routing Service Protocol NIC 'cwc': Cable & Wireless Communications NIC 'gktmp': Gatekeeper Transaction Message Protocol NIC 'incrp': Intelligent Network Call Routing Protocol NIC 'mci': MCI NIC 'nortel': Nortel NIC 'ntl': ntl Group Ltd. NIC 'sprint': Sprint NIC 'ss7in': Signaling System 7 Intelligent Network NIC 'stentor': Stentor NIC 'timINAP': Telecom Italia Mobile Intelligent Network Application Protocol NIC")
_CccaNicStatus_Type = CcaComponentStatus
_CccaNicStatus_Object = MibTableColumn
cccaNicStatus = _CccaNicStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 2, 1, 3),
    _CccaNicStatus_Type()
)
cccaNicStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaNicStatus.setStatus("current")
if mibBuilder.loadTexts:
    cccaNicStatus.setDescription("The NIC status is the last known status of the enterprise contact center application network interface controller functional component.")
_CccaLoggerTable_Object = MibTable
cccaLoggerTable = _CccaLoggerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cccaLoggerTable.setStatus("current")
if mibBuilder.loadTexts:
    cccaLoggerTable.setDescription("The logger table lists the enterprise contact center application logger functional components installed and enabled on this server. The logger table has a sparse dependent relationship with the component table. The instance number acts as the primary index for the logger table in order to properly relate a logger component entry to the appropriate instance entry. The component index acts as the secondary index, relating the entry to the corresponding entry in the component table. The SNMP agent constructs the logger table at startup. Since loggers can only be configured while the enterprise contact center application is stopped, logger table entries cannot be added to or deleted from the table either by the agent or the management station when the application is running. The agent will update the values of logger entry objects as their values change when the application is running. All objects in this table are read-only to the management station.")
_CccaLoggerEntry_Object = MibTableRow
cccaLoggerEntry = _CccaLoggerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 3, 1)
)
cccaLoggerEntry.setIndexNames(
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceNumber"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentIndex"),
)
if mibBuilder.loadTexts:
    cccaLoggerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cccaLoggerEntry.setDescription("Each logger entry represents an enterprise contact center application logger functional component configured and enabled on the server. The logger component maintains the enterprise contact center solution configuration and real-time data store. The objects in each logger entry provide configuration and component status information.")
_CccaLoggerSide_Type = CcaComponentSide
_CccaLoggerSide_Object = MibTableColumn
cccaLoggerSide = _CccaLoggerSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 3, 1, 1),
    _CccaLoggerSide_Type()
)
cccaLoggerSide.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaLoggerSide.setStatus("current")
if mibBuilder.loadTexts:
    cccaLoggerSide.setDescription("The logger side indicates which of the duplex pair this entry represents of an enterprise contact center application fault tolerant logger functional component. The logger side value is either 'A' or 'B'. For simplex configurations, the logger side value defaults to 'A'.")


class _CccaLoggerType_Type(Integer32):
    """Custom type cccaLoggerType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("standard", 1),
          ("nam", 2),
          ("cicm", 3))
    )


_CccaLoggerType_Type.__name__ = "Integer32"
_CccaLoggerType_Object = MibTableColumn
cccaLoggerType = _CccaLoggerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 3, 1, 2),
    _CccaLoggerType_Type()
)
cccaLoggerType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaLoggerType.setStatus("current")
if mibBuilder.loadTexts:
    cccaLoggerType.setDescription("The logger type object indicates which type of enterprise contact center application logger is installed on this server. The logger type varies based on the configuration of the contact center solution. 'standard': The default logger type configured for an enterprise contact center solution. 'nam': The network application manager (NAM) logger type is installed at a telephony service provider and supports the routing of inbound voice calls to a customer intelligent contact management application solution. 'cicm': The customer intelligent contact manager (CICM) logger type is installed as part of a customer instance of an enterprise contact center application solution. The CICM component manages contacts routed by the NAM component, distributing contacts to customer premise peripheral devices or contact center agents.")
_CccaLoggerRouterSideAName_Type = InetAddressDNS
_CccaLoggerRouterSideAName_Object = MibTableColumn
cccaLoggerRouterSideAName = _CccaLoggerRouterSideAName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 3, 1, 3),
    _CccaLoggerRouterSideAName_Type()
)
cccaLoggerRouterSideAName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaLoggerRouterSideAName.setStatus("current")
if mibBuilder.loadTexts:
    cccaLoggerRouterSideAName.setDescription("The router side A name object holds the host name of the side 'A' router that this enterprise contact center application logger functional component is associated. The logger component must be connected to a router that is part of the same instance. The logger connects to the router via a 'private' interface -- a closed subnet that guarantees a quality of service level that will not impact the performance of the contact center application. This private subnet is not accessible by the management station. _____ | | | NMS | |_____| | Visible Subnet =======+===+==========+================+=============+======= | | | | ____|____ ___|__ ___|__ ____|____ | | | | | | | | | RouterA | | PG1A | | PG1B | | RouterB | |_________| |______| |______| |_________| | |____private_____| | | | =======+=======+=============================+=======+======= | Private Subnet | ____|____ ____|____ | | | | | LoggerA | | LoggerB | |_________| |_________|")
_CccaLoggerRouterSideBName_Type = InetAddressDNS
_CccaLoggerRouterSideBName_Object = MibTableColumn
cccaLoggerRouterSideBName = _CccaLoggerRouterSideBName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 3, 1, 4),
    _CccaLoggerRouterSideBName_Type()
)
cccaLoggerRouterSideBName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaLoggerRouterSideBName.setStatus("current")
if mibBuilder.loadTexts:
    cccaLoggerRouterSideBName.setDescription("The router side B name object holds the host name of the side 'B' router that this enterprise contact center application logger functional component is associated. The logger component must be connected to a router that is part of the same instance. The logger connects to the router via a 'private' interface -- a closed subnet that guarantees a quality of service level that will not impact the performance of the contact center application. This private subnet is not accessible by the management station. _____ | | | NMS | |_____| | Visible Subnet =======+===+==========+================+=============+======= | | | | ____|____ ___|__ ___|__ ____|____ | | | | | | | | | RouterA | | PG1A | | PG1B | | RouterB | |_________| |______| |______| |_________| | |____private_____| | | | =======+=======+=============================+=======+======= | Private Subnet | ____|____ ____|____ | | | | | LoggerA | | LoggerB | |_________| |_________|")
_CccaLoggerDuplexPairName_Type = InetAddressDNS
_CccaLoggerDuplexPairName_Object = MibTableColumn
cccaLoggerDuplexPairName = _CccaLoggerDuplexPairName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 3, 1, 5),
    _CccaLoggerDuplexPairName_Type()
)
cccaLoggerDuplexPairName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaLoggerDuplexPairName.setStatus("current")
if mibBuilder.loadTexts:
    cccaLoggerDuplexPairName.setDescription("The logger duplex pair name object is the host name of the duplex pair (i.e. the other side) server of an enterprise contact center application fault tolerant logger component. If this component is not part of a duplex pair (i.e. simplex), the object value will be the null string. The logger connects to its duplex pair via a 'private' interface -- a closed subnet that guarantees a quality of service level that will not impact the performance of the contact center application. This private subnet is not accessible by the management station.")
_CccaLoggerHDSReplication_Type = TruthValue
_CccaLoggerHDSReplication_Object = MibTableColumn
cccaLoggerHDSReplication = _CccaLoggerHDSReplication_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 3, 1, 6),
    _CccaLoggerHDSReplication_Type()
)
cccaLoggerHDSReplication.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaLoggerHDSReplication.setStatus("current")
if mibBuilder.loadTexts:
    cccaLoggerHDSReplication.setDescription("The logger HDS replication Boolean object indicates whether the logger component will be replicating data to a distributor AW Historical Data Server (HDS). If 'true', the logger feeds historical data at regular intervals to the HDS for long-term storage. In this configuration, administrator reports are generated by accessing data from the HDS rather than the logger in order to remove the performance impact of reporting on the logger.")
_CccaLoggerAvgDBWriteTime_Type = Unsigned32
_CccaLoggerAvgDBWriteTime_Object = MibTableColumn
cccaLoggerAvgDBWriteTime = _CccaLoggerAvgDBWriteTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 3, 1, 7),
    _CccaLoggerAvgDBWriteTime_Type()
)
cccaLoggerAvgDBWriteTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaLoggerAvgDBWriteTime.setStatus("current")
if mibBuilder.loadTexts:
    cccaLoggerAvgDBWriteTime.setUnits("hundred nanoseconds")
if mibBuilder.loadTexts:
    cccaLoggerAvgDBWriteTime.setDescription("The logger average database write time expresses the average amount of time, in 100 nanosecond units, required to write data to a table in the central controller database. This value represents the average time per write of the last 100 write operations. This object is a good indicator of contention for database access.")
_CccaDistAwTable_Object = MibTable
cccaDistAwTable = _CccaDistAwTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 4)
)
if mibBuilder.loadTexts:
    cccaDistAwTable.setStatus("current")
if mibBuilder.loadTexts:
    cccaDistAwTable.setDescription("The distributor administrator workstation (AW) (also known as the administration and data server) table lists the enterprise contact center application distributor AW functional components installed and enabled on this server. The distributor AW table has a sparse dependent relationship with the component table. The instance number acts as the primary index for the distributor AW table in order to properly relate a distributor AW component entry to the appropriate instance entry. The component index acts as the secondary index, relating the entry to the corresponding entry in the component table. The SNMP agent constructs the distributor AW table at startup. Since distributor AWs can only be configured while the enterprise contact center application is stopped, distributor AW table entries cannot be added to or deleted from the table either by the agent or the management station when the application is running. The agent will update the values of distributor AW entry objects as their values change when the application is running. All objects in this table are read- only to the management station.")
_CccaDistAwEntry_Object = MibTableRow
cccaDistAwEntry = _CccaDistAwEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 4, 1)
)
cccaDistAwEntry.setIndexNames(
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceNumber"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentIndex"),
)
if mibBuilder.loadTexts:
    cccaDistAwEntry.setStatus("current")
if mibBuilder.loadTexts:
    cccaDistAwEntry.setDescription("Each distributor administrator workstation (AW) (also known as the administration and data server) entry represents an enterprise contact center application distributor AW functional component configured on this server. The distributor AW component maintains a configuration, historical and 'detail data' database that serves one or more reporting clients or provides a data feed to data archival or aggregation components. The objects in each distributor AW entry provide configuration and component status information.")
_CccaDistAwSide_Type = CcaComponentSide
_CccaDistAwSide_Object = MibTableColumn
cccaDistAwSide = _CccaDistAwSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 4, 1, 1),
    _CccaDistAwSide_Type()
)
cccaDistAwSide.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDistAwSide.setStatus("deprecated")
if mibBuilder.loadTexts:
    cccaDistAwSide.setDescription("The distributor administrator workstation (AW) (also known as the administration and data server) side indicates which of the duplex pair this entry represents of an enterprise contact center application distributor AW functional component. The Distributor Admin Workstation implements an N+1 fault tolerance model vs. the 1+1 model implemented by the Router and Peripheral Gateways. As such, this object has been deprecated since it is inconsistent with the Dist AW fault tolerance model.")


class _CccaDistAwType_Type(Integer32):
    """Custom type cccaDistAwType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("standard", 0),
          ("nam", 1),
          ("cicm", 2))
    )


_CccaDistAwType_Type.__name__ = "Integer32"
_CccaDistAwType_Object = MibTableColumn
cccaDistAwType = _CccaDistAwType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 4, 1, 2),
    _CccaDistAwType_Type()
)
cccaDistAwType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDistAwType.setStatus("current")
if mibBuilder.loadTexts:
    cccaDistAwType.setDescription("The distributor administrator workstation (AW) (also known as the administration and data server) type object indicates which type of enterprise contact center application distributor AW is installed on this server. The distributor AW type varies based on the size and configuration of the contact center solution. 'standard': The default distributor AW type configured for an enterprise contact center solution. 'nam': The network application manager (NAM) distributor AW type is installed at a telephony service provider. 'cicm': The customer intelligent contact manager (CICM) distributor AW type is installed as part of a customer instance of an enterprise contact center hosted application solution.")
_CccaDistAwAdminSiteName_Type = SnmpAdminString
_CccaDistAwAdminSiteName_Object = MibTableColumn
cccaDistAwAdminSiteName = _CccaDistAwAdminSiteName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 4, 1, 3),
    _CccaDistAwAdminSiteName_Type()
)
cccaDistAwAdminSiteName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDistAwAdminSiteName.setStatus("current")
if mibBuilder.loadTexts:
    cccaDistAwAdminSiteName.setDescription("The distributor administrator workstation (AW) (also known as the administration and data server) administrative site name is a user-defined textual name that uniquely identifies the location or the configuration of the distributor AW component.")
_CccaDistAwRouterSideAName_Type = InetAddressDNS
_CccaDistAwRouterSideAName_Object = MibTableColumn
cccaDistAwRouterSideAName = _CccaDistAwRouterSideAName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 4, 1, 4),
    _CccaDistAwRouterSideAName_Type()
)
cccaDistAwRouterSideAName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDistAwRouterSideAName.setStatus("current")
if mibBuilder.loadTexts:
    cccaDistAwRouterSideAName.setDescription("The distributor administrator workstation (AW) (also known as the administration and data server) router side A name object holds the host name of the side 'A' router that this enterprise contact center application distributor AW functional component is associated. The distributor AW component must be connected to a router that is part of the same instance. If the side B router is the active router and a failure occurs, the side A router then immediately assumes the role. In this case, the distributor AW will lose its connection to the side B router and thus use this object value to connect to the side A router.")
_CccaDistAwRouterSideBName_Type = InetAddressDNS
_CccaDistAwRouterSideBName_Object = MibTableColumn
cccaDistAwRouterSideBName = _CccaDistAwRouterSideBName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 4, 1, 5),
    _CccaDistAwRouterSideBName_Type()
)
cccaDistAwRouterSideBName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDistAwRouterSideBName.setStatus("current")
if mibBuilder.loadTexts:
    cccaDistAwRouterSideBName.setDescription("The distributor administrator workstation (AW) (also known as the administration and data server) router side B name object holds the host name of the side 'B' router that this enterprise contact center distributor AW functional component is associated. The distributor AW component must be connected to a router that is part of the same instance. If the side A router is the active router and a failure occurs, the side B router then immediately assumes the role. In this case, the distributor AW will lose its connection to the side A router and thus use this object value to connect to the side B router.")
_CccaDistAwLoggerSideAName_Type = InetAddressDNS
_CccaDistAwLoggerSideAName_Object = MibTableColumn
cccaDistAwLoggerSideAName = _CccaDistAwLoggerSideAName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 4, 1, 6),
    _CccaDistAwLoggerSideAName_Type()
)
cccaDistAwLoggerSideAName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDistAwLoggerSideAName.setStatus("current")
if mibBuilder.loadTexts:
    cccaDistAwLoggerSideAName.setDescription("The distributor administrator workstation (AW) (also known as the administration and data server) logger side A name object holds the host name of the side 'A' logger that this enterprise contact center application distributor AW functional component is associated. The distributor AW component must be connected to a logger that is part of the same instance. If the side B logger is the active logger and a failure occurs, the side A logger then immediately assumes the role. In this case, the distributor AW will lose its connection to the side B logger and thus use this object value to connect to the side A logger.")
_CccaDistAwLoggerSideBName_Type = InetAddressDNS
_CccaDistAwLoggerSideBName_Object = MibTableColumn
cccaDistAwLoggerSideBName = _CccaDistAwLoggerSideBName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 4, 1, 7),
    _CccaDistAwLoggerSideBName_Type()
)
cccaDistAwLoggerSideBName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDistAwLoggerSideBName.setStatus("current")
if mibBuilder.loadTexts:
    cccaDistAwLoggerSideBName.setDescription("The distributor administrator workstation (AW) (also known as the administration and data server) logger side B name object holds the host name of the side 'B' logger that this enterprise contact center application distributor AW functional component is associated. The distributor AW component must be connected to a logger that is part of the same instance. If the side A logger is the active logger and a failure occurs, the side B logger then immediately assumes the role. In this case, the distributor AW will lose its connection to the side A logger and thus use this object value to connect to the side B logger.")
_CccaDistAwDuplexPairName_Type = InetAddressDNS
_CccaDistAwDuplexPairName_Object = MibTableColumn
cccaDistAwDuplexPairName = _CccaDistAwDuplexPairName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 4, 1, 8),
    _CccaDistAwDuplexPairName_Type()
)
cccaDistAwDuplexPairName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDistAwDuplexPairName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cccaDistAwDuplexPairName.setDescription("The distributor administrator workstation (AW) (also known as the administration and data server) duplex pair name object is the host name of the duplex pair (i.e. the other side) server of an enterprise contact center application distributor AW component. If this component is not part of a duplex pair (i.e. simplex), the object value will be the null string. The Distributor Admin Workstation implements an N+1 fault tolerance model vs. the 1+1 model implemented by the Router and Peripheral Gateways. As such, this object has been deprecated since it is inconsistent with the Dist AW fault tolerance model.")
_CccaDistAwHDSEnabled_Type = TruthValue
_CccaDistAwHDSEnabled_Object = MibTableColumn
cccaDistAwHDSEnabled = _CccaDistAwHDSEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 4, 1, 9),
    _CccaDistAwHDSEnabled_Type()
)
cccaDistAwHDSEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDistAwHDSEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cccaDistAwHDSEnabled.setDescription("The distributor administrator workstation (AW) (also known as the administration and data server) HDS enabled Boolean object indicates whether this enterprise contact center application distributor AW has a historical database server (HDS) configured and enabled. If so, this distributor AW will receive replicated data from the logger at periodic intervals and add the data to the HDS. Administration clients will generate reports based on the data in this HDS.")
_CccaDistAwWebViewEnabled_Type = TruthValue
_CccaDistAwWebViewEnabled_Object = MibTableColumn
cccaDistAwWebViewEnabled = _CccaDistAwWebViewEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 4, 1, 10),
    _CccaDistAwWebViewEnabled_Type()
)
cccaDistAwWebViewEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDistAwWebViewEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cccaDistAwWebViewEnabled.setDescription("The distributor administrator workstation (AW) (also known as the administration and data server) WebView enabled Boolean object indicates whether this enterprise contact center application distributor AW has a web-based reporting server (WebView) configured and enabled. Having WebView configured and enabled does not imply that a historical database is also present on this server; the data may be accessed by the WebView server from a database on a different host.")
_CccaDistAwWebViewServerName_Type = SnmpAdminString
_CccaDistAwWebViewServerName_Object = MibTableColumn
cccaDistAwWebViewServerName = _CccaDistAwWebViewServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 4, 1, 11),
    _CccaDistAwWebViewServerName_Type()
)
cccaDistAwWebViewServerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDistAwWebViewServerName.setStatus("current")
if mibBuilder.loadTexts:
    cccaDistAwWebViewServerName.setDescription("The distributor administrator workstation (AW) (also known as the administration and data server) WebView server name object holds the server (universal naming convention (UNC)) name of the server where the enterprise contact center application database resides. The WebView server accesses this database to serve WebView client reports.")
_CccaDistAwWebReskillingURL_Type = SnmpAdminString
_CccaDistAwWebReskillingURL_Object = MibTableColumn
cccaDistAwWebReskillingURL = _CccaDistAwWebReskillingURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 4, 1, 12),
    _CccaDistAwWebReskillingURL_Type()
)
cccaDistAwWebReskillingURL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDistAwWebReskillingURL.setStatus("current")
if mibBuilder.loadTexts:
    cccaDistAwWebReskillingURL.setDescription("The distributor administrator workstation (AW) (also known as the administration and data server) web reskilling URL object holds the URL for the contact center application web reskilling tool. The web reskilling tool allows contact center administrators and supervisors to reskill agents (reassign contact center agents to different skill groups allowing them to take calls of a different topic).")
_CccaPgTable_Object = MibTable
cccaPgTable = _CccaPgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 5)
)
if mibBuilder.loadTexts:
    cccaPgTable.setStatus("current")
if mibBuilder.loadTexts:
    cccaPgTable.setDescription("The PG table lists the enterprise contact center application peripheral gateway functional components installed and enabled on this server. The peripheral gateway table has a sparse dependent relationship with the component table. The instance number acts as the primary index for the peripheral gateway table in order to properly relate a peripheral gateway component entry to the appropriate instance entry. The component index acts as the secondary index, relating the entry to the corresponding entry in the component table. The SNMP agent constructs the peripheral gateway table at startup. Since peripheral gateways can only be configured while the enterprise contact center application is stopped, peripheral gateway table entries cannot be added to or deleted from the table either by the agent or the management station when the application is running. The agent will update the values of peripheral gateway entry objects as their values change when the application is running. All objects in this table are read-only to the management station.")
_CccaPgEntry_Object = MibTableRow
cccaPgEntry = _CccaPgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 5, 1)
)
cccaPgEntry.setIndexNames(
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceNumber"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentIndex"),
)
if mibBuilder.loadTexts:
    cccaPgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cccaPgEntry.setDescription("Each PG entry represents an enterprise contact center application peripheral gateway functional component configured on the server. The peripheral gateway component provides an interface to one or more peripheral devices such as a private branch exchange (PBX) or a voice response unit (VRU). The objects in each PG entry provide configuration and component status information as well as a count of peripheral interface manager (PIM) subcomponents that have been configured and enabled.")


class _CccaPgNumber_Type(Unsigned32):
    """Custom type cccaPgNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 80),
    )


_CccaPgNumber_Type.__name__ = "Unsigned32"
_CccaPgNumber_Object = MibTableColumn
cccaPgNumber = _CccaPgNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 5, 1, 1),
    _CccaPgNumber_Type()
)
cccaPgNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPgNumber.setStatus("deprecated")
if mibBuilder.loadTexts:
    cccaPgNumber.setDescription("The PG number is a user-defined numeric identifier for this enterprise contact center application peripheral gateway. The value is limited by the contact center application to a value between 1 and 80; 80 is the maximum number of peripheral gateways supported by the application. This object has been deprecated since its range is now inappropriate; the number of peripheral gateways supported in a deployment increased to 150 in ICM/CC version 7.5 and again up to 250 in ICM/CC version 8.0.")
_CccaPgSide_Type = CcaComponentSide
_CccaPgSide_Object = MibTableColumn
cccaPgSide = _CccaPgSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 5, 1, 2),
    _CccaPgSide_Type()
)
cccaPgSide.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPgSide.setStatus("current")
if mibBuilder.loadTexts:
    cccaPgSide.setDescription("The PG side indicates which of the duplex pair this entry represents of an enterprise contact center application fault tolerant peripheral gateway functional component. The PG side value is either 'A' or 'B'. For simplex configurations, the PG side value defaults to 'A'.")
_CccaPgRouterSideAName_Type = InetAddressDNS
_CccaPgRouterSideAName_Object = MibTableColumn
cccaPgRouterSideAName = _CccaPgRouterSideAName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 5, 1, 3),
    _CccaPgRouterSideAName_Type()
)
cccaPgRouterSideAName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPgRouterSideAName.setStatus("current")
if mibBuilder.loadTexts:
    cccaPgRouterSideAName.setDescription("The PG router side A name object holds the host name of the side A router that this enterprise contact center application peripheral gateway functional component is associated. The peripheral gateway component must be connected to a router that is part of the same instance. If the side B router is the active router and a failure occurs, the side A router then immediately assumes the role. In this case, the peripheral gateway will lose its connection to the side B router and thus use this object value to connect to the side A router.")
_CccaPgRouterSideBName_Type = InetAddressDNS
_CccaPgRouterSideBName_Object = MibTableColumn
cccaPgRouterSideBName = _CccaPgRouterSideBName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 5, 1, 4),
    _CccaPgRouterSideBName_Type()
)
cccaPgRouterSideBName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPgRouterSideBName.setStatus("current")
if mibBuilder.loadTexts:
    cccaPgRouterSideBName.setDescription("The PG router side B name object holds the host name of the side B router that this enterprise contact center application peripheral gateway functional component is associated. The peripheral gateway component must be connected to a router that is part of the same instance. If the side A router is the active router and a failure occurs, the side B router then immediately assumes the role. In this case, the peripheral gateway will lose its connection to the side A router and thus use this object value to connect to the side B router.")
_CccaPgDuplexPairName_Type = InetAddressDNS
_CccaPgDuplexPairName_Object = MibTableColumn
cccaPgDuplexPairName = _CccaPgDuplexPairName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 5, 1, 5),
    _CccaPgDuplexPairName_Type()
)
cccaPgDuplexPairName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPgDuplexPairName.setStatus("current")
if mibBuilder.loadTexts:
    cccaPgDuplexPairName.setDescription("The PG duplex pair name object is the host name of the duplex pair (i.e. the other side) server of an enterprise contact center application fault tolerant peripheral gateway component. If this component is not part of a duplex pair (i.e. simplex), the object value will be the null string.")


class _CccaPgPimCount_Type(Gauge32):
    """Custom type cccaPgPimCount based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CccaPgPimCount_Type.__name__ = "Gauge32"
_CccaPgPimCount_Object = MibTableColumn
cccaPgPimCount = _CccaPgPimCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 5, 1, 6),
    _CccaPgPimCount_Type()
)
cccaPgPimCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPgPimCount.setStatus("current")
if mibBuilder.loadTexts:
    cccaPgPimCount.setDescription("The PG PIM count object indicates the number of peripheral interface managers configured and enabled for this enterprise contact center application peripheral gateway functional component. This value is limited to 32 - this is the maximum number of PIMs supported on a single peripheral gateway.")
_CccaPgCallsInProgress_Type = Gauge32
_CccaPgCallsInProgress_Object = MibTableColumn
cccaPgCallsInProgress = _CccaPgCallsInProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 5, 1, 7),
    _CccaPgCallsInProgress_Type()
)
cccaPgCallsInProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPgCallsInProgress.setStatus("current")
if mibBuilder.loadTexts:
    cccaPgCallsInProgress.setUnits("calls")
if mibBuilder.loadTexts:
    cccaPgCallsInProgress.setDescription("The calls in progress object shows the number of calls that are currently active and being managed/monitored by this peripheral gateway.")
_CccaPgAgentsLoggedOn_Type = Gauge32
_CccaPgAgentsLoggedOn_Object = MibTableColumn
cccaPgAgentsLoggedOn = _CccaPgAgentsLoggedOn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 5, 1, 8),
    _CccaPgAgentsLoggedOn_Type()
)
cccaPgAgentsLoggedOn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPgAgentsLoggedOn.setStatus("current")
if mibBuilder.loadTexts:
    cccaPgAgentsLoggedOn.setUnits("agents")
if mibBuilder.loadTexts:
    cccaPgAgentsLoggedOn.setDescription("The agents logged On object shows the number of agents associated with this peripheral gateway that are currently logged on and are being managed/monitored by this peripheral gateway.")
_CccaPgAgentsReady_Type = Gauge32
_CccaPgAgentsReady_Object = MibTableColumn
cccaPgAgentsReady = _CccaPgAgentsReady_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 5, 1, 9),
    _CccaPgAgentsReady_Type()
)
cccaPgAgentsReady.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPgAgentsReady.setStatus("current")
if mibBuilder.loadTexts:
    cccaPgAgentsReady.setUnits("agents")
if mibBuilder.loadTexts:
    cccaPgAgentsReady.setDescription("The agents ready object shows the number of agents associated with this peripheral gateway that are currently logged on and in a 'Ready' state, i.e., ready to receive calls.")
_CccaPgAgentsTalking_Type = Gauge32
_CccaPgAgentsTalking_Object = MibTableColumn
cccaPgAgentsTalking = _CccaPgAgentsTalking_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 5, 1, 10),
    _CccaPgAgentsTalking_Type()
)
cccaPgAgentsTalking.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPgAgentsTalking.setStatus("current")
if mibBuilder.loadTexts:
    cccaPgAgentsTalking.setUnits("agents")
if mibBuilder.loadTexts:
    cccaPgAgentsTalking.setDescription("The agents talking object shows the number of agents associated with this peripheral gateway that are currently logged on and taking a call (in a 'Talking' state.")
_CccaPgID_Type = Unsigned32
_CccaPgID_Object = MibTableColumn
cccaPgID = _CccaPgID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 5, 1, 11),
    _CccaPgID_Type()
)
cccaPgID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPgID.setStatus("current")
if mibBuilder.loadTexts:
    cccaPgID.setDescription("The PG number is a unique numeric identifier for this enterprise contact center application peripheral gateway. The identifier is assigned by the contact center application.")
_CccaPimTable_Object = MibTable
cccaPimTable = _CccaPimTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 6)
)
if mibBuilder.loadTexts:
    cccaPimTable.setStatus("current")
if mibBuilder.loadTexts:
    cccaPimTable.setDescription("The PIM table lists the enterprise contact center application peripheral interface managers (PIM) configured and enabled on this peripheral gateway functional component. The PIM table is dependent upon both the instance table and the PG table; the instance index acts as the primary index and the PG index a secondary index. This indexing method ensures that PIM entries are properly related to its parent peripheral gateway and to the appropriate instance. The PIM table has an expansion dependent relationship with the peripheral gateway table. There may be one or more PIM entries associated with a single peripheral gateway entry. The instance index acts as the primary index and the component index a secondary index. This indexing method ensures that PIM entries are properly related to its parent peripheral gateway and to the appropriate instance. The SNMP agent assigns the PIM number, based upon the configuration, when each PIM table entry is created. The SNMP agent constructs the PIM table at startup. Since PIMs can only be configured while the enterprise contact center application is stopped, PIM table entries cannot be added to or deleted from the table either by the agent or the management station when the application is running. The agent will update PIM entry objects as their values change when the application is running. All objects in this table are read-only to the management station.")
_CccaPimEntry_Object = MibTableRow
cccaPimEntry = _CccaPimEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 6, 1)
)
cccaPimEntry.setIndexNames(
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceNumber"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentIndex"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaPimNumber"),
)
if mibBuilder.loadTexts:
    cccaPimEntry.setStatus("current")
if mibBuilder.loadTexts:
    cccaPimEntry.setDescription("Each PIM entry represents an enterprise contact center application peripheral interface manager functional component configured on the server. The PIM component provides an interface between the enterprise contact center application and a telephony switch: a private branch exchange (PBX), an automatic call distributor (ACD) or a voice response unit (VRU). The objects in each PIM entry provide PIM type information, the current status of the PIM functional component and the host name of the telephony switch it interfaces.")


class _CccaPimNumber_Type(Unsigned32):
    """Custom type cccaPimNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CccaPimNumber_Type.__name__ = "Unsigned32"
_CccaPimNumber_Object = MibTableColumn
cccaPimNumber = _CccaPimNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 6, 1, 1),
    _CccaPimNumber_Type()
)
cccaPimNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cccaPimNumber.setStatus("current")
if mibBuilder.loadTexts:
    cccaPimNumber.setDescription("The PIM number is the numeric identifier for this enterprise contact center application PIM. This object value is a user-defined numeric value and is limited to a maximum of 32 since this is the maximum number of PIMs supported on a single peripheral gateway.")
_CccaPimPeripheralName_Type = SnmpAdminString
_CccaPimPeripheralName_Object = MibTableColumn
cccaPimPeripheralName = _CccaPimPeripheralName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 6, 1, 2),
    _CccaPimPeripheralName_Type()
)
cccaPimPeripheralName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPimPeripheralName.setStatus("current")
if mibBuilder.loadTexts:
    cccaPimPeripheralName.setDescription("The PIM peripheral name is the user-defined textual name of the enterprise contact center application PIM. This name uniquely identifies the PIM.")
_CccaPimPeripheralType_Type = CcaPeripheralType
_CccaPimPeripheralType_Object = MibTableColumn
cccaPimPeripheralType = _CccaPimPeripheralType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 6, 1, 3),
    _CccaPimPeripheralType_Type()
)
cccaPimPeripheralType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPimPeripheralType.setStatus("current")
if mibBuilder.loadTexts:
    cccaPimPeripheralType.setDescription("The PIM peripheral type object specifies the type of the enterprise contact center application PIM, e.g. the brand name and/or model of the automatic call distributor (ACD), private branch exchange (PBX) or voice response unit (VRU).")
_CccaPimStatus_Type = CcaComponentStatus
_CccaPimStatus_Object = MibTableColumn
cccaPimStatus = _CccaPimStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 6, 1, 4),
    _CccaPimStatus_Type()
)
cccaPimStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPimStatus.setStatus("current")
if mibBuilder.loadTexts:
    cccaPimStatus.setDescription("The PIM status object holds the last known status of the enterprise contact center application peripheral interface manager functional component.")
_CccaPimPeripheralHostName_Type = InetAddressDNS
_CccaPimPeripheralHostName_Object = MibTableColumn
cccaPimPeripheralHostName = _CccaPimPeripheralHostName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 6, 1, 5),
    _CccaPimPeripheralHostName_Type()
)
cccaPimPeripheralHostName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaPimPeripheralHostName.setStatus("current")
if mibBuilder.loadTexts:
    cccaPimPeripheralHostName.setDescription("The PIM peripheral host name object holds the host name or IP address of the peripheral (the PBX, ACD or VRU) that the enterprise contact center application PIM will be connected. If there are multiple interfaces to the peripheral, each host name or IP address will be separated by a comma.")
_CccaCgTable_Object = MibTable
cccaCgTable = _CccaCgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 7)
)
if mibBuilder.loadTexts:
    cccaCgTable.setStatus("current")
if mibBuilder.loadTexts:
    cccaCgTable.setDescription("The CG table lists the enterprise contact center application computer telephony integration (CTI) gateway functional components installed and enabled on this server. The CTI gateway table has a sparse dependent relationship with the component table. The instance number acts as the primary index for the CTI gateway table in order to properly relate a CTI gateway component entry to the appropriate instance entry. The component index acts as the secondary index, relating the entry to the corresponding entry in the component table. The SNMP agent constructs the CTI gateway table at startup. Since CTI gateways can only be configured while the enterprise contact center application is stopped, CTI gateway table entries cannot be added to or deleted from the table either by the agent or the management station when the application is running. The agent will update the values of CTI gateway entry objects as their values change when the application is running. All objects in this table are read-only to the management station.")
_CccaCgEntry_Object = MibTableRow
cccaCgEntry = _CccaCgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 7, 1)
)
cccaCgEntry.setIndexNames(
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceNumber"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentIndex"),
)
if mibBuilder.loadTexts:
    cccaCgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cccaCgEntry.setDescription("Each CG entry represents an enterprise contact center application CTI gateway functional component configured and enabled on the server. The CTI gateway is the solution integration point for desktop CTI clients. The objects in each CG entry provide configuration and component status information.")


class _CccaCgNumber_Type(Unsigned32):
    """Custom type cccaCgNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 80),
    )


_CccaCgNumber_Type.__name__ = "Unsigned32"
_CccaCgNumber_Object = MibTableColumn
cccaCgNumber = _CccaCgNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 7, 1, 1),
    _CccaCgNumber_Type()
)
cccaCgNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCgNumber.setStatus("deprecated")
if mibBuilder.loadTexts:
    cccaCgNumber.setDescription("The CG number is a numeric identifier for this enterprise contact center application CTI gateway. This is a user- defined numeric value and may not be identical to the table index. The value is limited by the contact center application to a value between 1 and 80 as this is the maximum number of CTI gateways supported by the application. This object has been deprecated since its range is now inappropriate; the number of CTI gateways supported in a deployment increased to 150 in ICM/CC version 7.5 and again up to 250 in ICM/CC version 8.0.")
_CccaCgSide_Type = CcaComponentSide
_CccaCgSide_Object = MibTableColumn
cccaCgSide = _CccaCgSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 7, 1, 2),
    _CccaCgSide_Type()
)
cccaCgSide.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCgSide.setStatus("current")
if mibBuilder.loadTexts:
    cccaCgSide.setDescription("The CG side indicates which of the duplex pair this entry represents of an enterprise contact center application fault tolerant CTI gateway functional component. The CG side value is either 'A' or 'B'. For simplex configurations, the CG side value defaults to 'A'.")
_CccaCgPgSideAName_Type = InetAddressDNS
_CccaCgPgSideAName_Object = MibTableColumn
cccaCgPgSideAName = _CccaCgPgSideAName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 7, 1, 3),
    _CccaCgPgSideAName_Type()
)
cccaCgPgSideAName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCgPgSideAName.setStatus("current")
if mibBuilder.loadTexts:
    cccaCgPgSideAName.setDescription("The CG PG side A name object holds the host name of the side A peripheral gateway (PG) that this enterprise contact center application CTI gateway (CG) functional component is associated. The CG component must be connected to a PG that is part of the same instance. If the side B PG is the active PG and a failure occurs, the side A PG then immediately assumes the role. In this case, the CG will lose its connection to the side B PG and thus use this object value to connect to the side A PG.")
_CccaCgPgSideBName_Type = InetAddressDNS
_CccaCgPgSideBName_Object = MibTableColumn
cccaCgPgSideBName = _CccaCgPgSideBName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 7, 1, 4),
    _CccaCgPgSideBName_Type()
)
cccaCgPgSideBName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCgPgSideBName.setStatus("current")
if mibBuilder.loadTexts:
    cccaCgPgSideBName.setDescription("The CG PG side B name object holds the host name of the side 'B' peripheral gateway (PG) that this enterprise contact center application CTI gateway (CG) functional component is associated. The CG component must be connected to a PG that is part of the same instance. If the side A PG is the active PG and a failure occurs, the side B PG then immediately assumes the role. In this case, the CG will lose its connection to the side A PG and thus use this object value to connect to the side B PG.")
_CccaCgDuplexPairName_Type = InetAddressDNS
_CccaCgDuplexPairName_Object = MibTableColumn
cccaCgDuplexPairName = _CccaCgDuplexPairName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 7, 1, 5),
    _CccaCgDuplexPairName_Type()
)
cccaCgDuplexPairName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCgDuplexPairName.setStatus("current")
if mibBuilder.loadTexts:
    cccaCgDuplexPairName.setDescription("The CG duplex pair name object is the host name of the duplex pair (i.e. the other side) server of an enterprise contact center application fault tolerant CTI gateway component. If this component is not part of a duplex pair (i.e. simplex), the object value will be the null string.")
_CccaCgOpenSessions_Type = Gauge32
_CccaCgOpenSessions_Object = MibTableColumn
cccaCgOpenSessions = _CccaCgOpenSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 7, 1, 6),
    _CccaCgOpenSessions_Type()
)
cccaCgOpenSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCgOpenSessions.setStatus("current")
if mibBuilder.loadTexts:
    cccaCgOpenSessions.setDescription("The CG open sessions object indicates the number of sessions (connections) that have been established between the CTI Gateway and CTI clients. These are active sessions that are functioning normally.")
_CccaCgOtherSessions_Type = Gauge32
_CccaCgOtherSessions_Object = MibTableColumn
cccaCgOtherSessions = _CccaCgOtherSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 7, 1, 7),
    _CccaCgOtherSessions_Type()
)
cccaCgOtherSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCgOtherSessions.setStatus("current")
if mibBuilder.loadTexts:
    cccaCgOtherSessions.setDescription("The CG other sessions object indicates the total number of sessions (connections) between the CTI Gateway and CTI clients that are not normal, open/active sessions. This includes sessions that are 'opening' (not yet established and initialized), session that are 'closing' (connections being torn down) as well as sessions that are in an 'unknown' state and sessions that have failed. While this object value will fluctuate from time to time, during normal operation, it will stabilize. A steadily increasing value indicates a problem that should be investigated.")
_CccaCgID_Type = Unsigned32
_CccaCgID_Object = MibTableColumn
cccaCgID = _CccaCgID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 7, 1, 8),
    _CccaCgID_Type()
)
cccaCgID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCgID.setStatus("current")
if mibBuilder.loadTexts:
    cccaCgID.setDescription("The CG number is a unique numeric identifier for this enterprise contact center application CTI gateway. The identifier is assigned by the contact center application.")
_CccaCtiOsTable_Object = MibTable
cccaCtiOsTable = _CccaCtiOsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 8)
)
if mibBuilder.loadTexts:
    cccaCtiOsTable.setStatus("current")
if mibBuilder.loadTexts:
    cccaCtiOsTable.setDescription("The CTI OS table lists the enterprise contact center application computer telephony integration object server (CTI OS) functional components installed and enabled on this server. The CTI OS table has a sparse dependent relationship with the component table. The instance number acts as the primary index for the CTI OS table in order to properly relate a CTI OS component entry to the appropriate instance entry. The component index acts as the secondary index, relating the entry to the corresponding entry in the component table. The SNMP agent constructs the CTI OS table at startup. Since CTI OS components can only be configured while the enterprise contact center application is stopped, CTI OS table entries cannot be added to or deleted from the table either by the agent or the management station when the application is running. The agent will update the values of CTI OS entry objects as their values change when the application is running. All objects in this table are read-only to the management station.")
_CccaCtiOsEntry_Object = MibTableRow
cccaCtiOsEntry = _CccaCtiOsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 8, 1)
)
cccaCtiOsEntry.setIndexNames(
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceNumber"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentIndex"),
)
if mibBuilder.loadTexts:
    cccaCtiOsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cccaCtiOsEntry.setDescription("Each CTI OS entry represents an enterprise contact center application CTI object server functional component configured on the server. The CTI object server, as compared to the CTI gateway, is a more intelligent and more scalable server for desktop CTI clients and offers a higher-level interface to those client applications. The objects in each CTI OS entry provide configuration and component status information.")
_CccaCtiOsServerName_Type = SnmpAdminString
_CccaCtiOsServerName_Object = MibTableColumn
cccaCtiOsServerName = _CccaCtiOsServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 8, 1, 1),
    _CccaCtiOsServerName_Type()
)
cccaCtiOsServerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCtiOsServerName.setStatus("current")
if mibBuilder.loadTexts:
    cccaCtiOsServerName.setDescription("The CTI OS server name object specifies the user-defined textual name assigned to this enterprise contact center application CTI OS component to uniquely identify it.")
_CccaCtiOsPeripheralName_Type = SnmpAdminString
_CccaCtiOsPeripheralName_Object = MibTableColumn
cccaCtiOsPeripheralName = _CccaCtiOsPeripheralName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 8, 1, 2),
    _CccaCtiOsPeripheralName_Type()
)
cccaCtiOsPeripheralName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCtiOsPeripheralName.setStatus("current")
if mibBuilder.loadTexts:
    cccaCtiOsPeripheralName.setDescription("The CTI OS peripheral name is the unique identifier for the peripheral that the enterprise contact center application CTI OS component is associated. This association links the CTI desktop clients with a particular peripheral PBX.")
_CccaCtiOsPeripheralType_Type = CcaPeripheralType
_CccaCtiOsPeripheralType_Object = MibTableColumn
cccaCtiOsPeripheralType = _CccaCtiOsPeripheralType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 8, 1, 3),
    _CccaCtiOsPeripheralType_Type()
)
cccaCtiOsPeripheralType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCtiOsPeripheralType.setStatus("current")
if mibBuilder.loadTexts:
    cccaCtiOsPeripheralType.setDescription("The CTI OS peripheral type object indicates the peripheral type that the enterprise contact center application CTI OS is associated. This also then identifies the peripheral PBX type that the CTI desktop clients are associated.")
_CccaCtiOsCgSideAName_Type = InetAddressDNS
_CccaCtiOsCgSideAName_Object = MibTableColumn
cccaCtiOsCgSideAName = _CccaCtiOsCgSideAName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 8, 1, 4),
    _CccaCtiOsCgSideAName_Type()
)
cccaCtiOsCgSideAName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCtiOsCgSideAName.setStatus("current")
if mibBuilder.loadTexts:
    cccaCtiOsCgSideAName.setDescription("The CTI OS CG side A name object holds the host name of the side A CTI gateway (CG) that this enterprise contact center application CTI object server (CTI OS) functional component is associated. The CTI OS component must be connected to a CG that is part of the same instance. If the side B CG is the active CG and a failure occurs, the side A CG then immediately assumes the role. In this case, CTI OS will lose its connection to the side B CG and thus use this object value to connect to the side A CG.")
_CccaCtiOsCgSideBName_Type = InetAddressDNS
_CccaCtiOsCgSideBName_Object = MibTableColumn
cccaCtiOsCgSideBName = _CccaCtiOsCgSideBName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 8, 1, 5),
    _CccaCtiOsCgSideBName_Type()
)
cccaCtiOsCgSideBName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCtiOsCgSideBName.setStatus("current")
if mibBuilder.loadTexts:
    cccaCtiOsCgSideBName.setDescription("The CTI OS CG side B name object holds the host name of the side B CTI gateway (CG) that this enterprise contact center application CTI object server (CTI OS) functional component is associated. The CTI OS component must be connected to a CG that is part of the same instance. If the side A CG is the active CG and a failure occurs, the side B CG then immediately assumes the role. In this case, CTI OS will lose its connection to the side A CG and thus use this object value to connect to the side B CG.")
_CccaCtiOsPeerName_Type = InetAddressDNS
_CccaCtiOsPeerName_Object = MibTableColumn
cccaCtiOsPeerName = _CccaCtiOsPeerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 8, 1, 6),
    _CccaCtiOsPeerName_Type()
)
cccaCtiOsPeerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCtiOsPeerName.setStatus("current")
if mibBuilder.loadTexts:
    cccaCtiOsPeerName.setDescription("The CTI OS peer name object is the host name of the peer server of an enterprise contact center application CTI object server functional component. If this component does not have a peer, the object value will be the null string. Note that the CTI OS component implements fault tolerance slightly differently than other components of the contact center solution. CTI OS maintains two active peer object servers to serve client desktop CTI applications. If a failure occurs on one of the two servers, its clients will connect to the peer server.")
_CccaCtiOsActiveClients_Type = Gauge32
_CccaCtiOsActiveClients_Object = MibTableColumn
cccaCtiOsActiveClients = _CccaCtiOsActiveClients_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 8, 1, 7),
    _CccaCtiOsActiveClients_Type()
)
cccaCtiOsActiveClients.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCtiOsActiveClients.setStatus("current")
if mibBuilder.loadTexts:
    cccaCtiOsActiveClients.setDescription("The active clients object holds the number of CTI OS active client mode desktop connections. This value indicates the total number of desktops connected to the CTI OS server. The number of desktops connected to the A and B side of CTI OS determine the total desktops connected through this instance of CTI OS server.")
_CccaCtiOsActiveMonitors_Type = Gauge32
_CccaCtiOsActiveMonitors_Object = MibTableColumn
cccaCtiOsActiveMonitors = _CccaCtiOsActiveMonitors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 8, 1, 8),
    _CccaCtiOsActiveMonitors_Type()
)
cccaCtiOsActiveMonitors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCtiOsActiveMonitors.setStatus("current")
if mibBuilder.loadTexts:
    cccaCtiOsActiveMonitors.setDescription("The active monitors object holds the number of CTI OS active monitor mode desktop connections. CTI OS only supports two monitor mode connections per each CTI OS server. This value indicates how many monitor mode connections are in use. Once there are two in use further monitor mode connection attempts are rejected.")
_CccaCtiOsCallsInProgress_Type = Gauge32
_CccaCtiOsCallsInProgress_Object = MibTableColumn
cccaCtiOsCallsInProgress = _CccaCtiOsCallsInProgress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 8, 1, 9),
    _CccaCtiOsCallsInProgress_Type()
)
cccaCtiOsCallsInProgress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCtiOsCallsInProgress.setStatus("current")
if mibBuilder.loadTexts:
    cccaCtiOsCallsInProgress.setDescription("The calls in progress object indicates the total number of active calls being tracked by CTI OS. This value shows how many calls are currently being handled by CTI OS. This value should go up and down based on the call arrival rate and the agent call completion rate.")
_CccaCtiOsCallsFailed_Type = Unsigned32
_CccaCtiOsCallsFailed_Object = MibTableColumn
cccaCtiOsCallsFailed = _CccaCtiOsCallsFailed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 8, 1, 10),
    _CccaCtiOsCallsFailed_Type()
)
cccaCtiOsCallsFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCtiOsCallsFailed.setStatus("current")
if mibBuilder.loadTexts:
    cccaCtiOsCallsFailed.setDescription("The calls failed object holds the total number of calls that failed via a failure event being reported to CTI OS. If this count begins to rise, the log file should be captured to gather more specific information on the failure events.")
_CccaCampaignMgrTable_Object = MibTable
cccaCampaignMgrTable = _CccaCampaignMgrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 9)
)
if mibBuilder.loadTexts:
    cccaCampaignMgrTable.setStatus("current")
if mibBuilder.loadTexts:
    cccaCampaignMgrTable.setDescription("The campaign manager table lists each enterprise contact center application Outbound Option Campaign Manager component configured on this server. Each entry in the table defines a separate campaign manager functional component. The campaign manager table has a sparse dependent relationship with the component table. The instance number acts as the primary index for the campaign manager table in order to properly relate a campaign manager component entry to the appropriate instance entry. The component index acts as the secondary index, relating the entry to the corresponding entry in the component table. The SNMP agent constructs the campaign manager table at startup. Since campaign managers can only be configured while the enterprise contact center application is stopped, campaign manager table entries cannot be added to or deleted from the table either by the agent or the management station when the application is running. The agent will update campaign manager entry objects as their values change when the application is running. All objects in this table are read- only to the management station.")
_CccaCampaignMgrEntry_Object = MibTableRow
cccaCampaignMgrEntry = _CccaCampaignMgrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 9, 1)
)
cccaCampaignMgrEntry.setIndexNames(
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceNumber"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentIndex"),
)
if mibBuilder.loadTexts:
    cccaCampaignMgrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cccaCampaignMgrEntry.setDescription("Each campaign manager entry represents an enterprise contact center application Outbound Option Campaign Manager server functional component configured on this server. The campaign manager component, which resides on the ICM/CC logger (side A), is responsible for: - Managing when a campaign runs. - Maintaining system and dialer configurations. - Making decisions about which contact records to retrieve from a campaign based upon configurable query rules and then delivering those contact records to dialers. - Distributing configuration data to the import process and all available dialers in the system. - Collecting real-time and historical data and sending it to the Router for subsequent storage and distribution. - Managing the Do Not Call list, ensuring no numbers on it are sent to the Dialers. The objects in each campaign manager entry provide configuration, performance and component status information.")
_CccaCampaignMgrDbUtilization_Type = Gauge32
_CccaCampaignMgrDbUtilization_Object = MibTableColumn
cccaCampaignMgrDbUtilization = _CccaCampaignMgrDbUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 9, 1, 1),
    _CccaCampaignMgrDbUtilization_Type()
)
cccaCampaignMgrDbUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCampaignMgrDbUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cccaCampaignMgrDbUtilization.setUnits("percent")
if mibBuilder.loadTexts:
    cccaCampaignMgrDbUtilization.setDescription("The campaign manager and import processes share a private database on the side A logger. The campaign manager database utilization object shows what percentage of allocated space in the database is currently utilized. An administrator should start paying attention when this value exceeds 80 percent.")
_CccaCampaignMgrQueueDepth_Type = Gauge32
_CccaCampaignMgrQueueDepth_Object = MibTableColumn
cccaCampaignMgrQueueDepth = _CccaCampaignMgrQueueDepth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 9, 1, 2),
    _CccaCampaignMgrQueueDepth_Type()
)
cccaCampaignMgrQueueDepth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCampaignMgrQueueDepth.setStatus("current")
if mibBuilder.loadTexts:
    cccaCampaignMgrQueueDepth.setUnits("entries")
if mibBuilder.loadTexts:
    cccaCampaignMgrQueueDepth.setDescription("The campaign manager is a multithreaded process. There is one main dispatch thread that is involved in most processing. The queue depth object indicates how many messages are queued to this internal dispatch thread. By default, the campaign manager will deliberately restart when this value exceeds 10,000 messages in queue as a self-defense mechanism; the administrator must then investigate the reason for this performance bottleneck.")
_CccaCampaignMgrAvgQueueTime_Type = Gauge32
_CccaCampaignMgrAvgQueueTime_Object = MibTableColumn
cccaCampaignMgrAvgQueueTime = _CccaCampaignMgrAvgQueueTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 9, 1, 3),
    _CccaCampaignMgrAvgQueueTime_Type()
)
cccaCampaignMgrAvgQueueTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCampaignMgrAvgQueueTime.setStatus("current")
if mibBuilder.loadTexts:
    cccaCampaignMgrAvgQueueTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cccaCampaignMgrAvgQueueTime.setDescription("The campaign manager is a multithreaded process; however, there is one main dispatch thread that is involved in most message processing. The average queue time object shows the average amount of time a message spends in the main dispatch thread queue awaiting processing (in milliseconds).")
_CccaCampaignMgrActiveDialers_Type = Gauge32
_CccaCampaignMgrActiveDialers_Object = MibTableColumn
cccaCampaignMgrActiveDialers = _CccaCampaignMgrActiveDialers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 9, 1, 4),
    _CccaCampaignMgrActiveDialers_Type()
)
cccaCampaignMgrActiveDialers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaCampaignMgrActiveDialers.setStatus("current")
if mibBuilder.loadTexts:
    cccaCampaignMgrActiveDialers.setUnits("dialers")
if mibBuilder.loadTexts:
    cccaCampaignMgrActiveDialers.setDescription("The campaign manager process feeds several dialer components which manage the dialing of customers for outbound campaigns. The active dialers counter indicates how many dialers are currently registered to this campaign manager.")
_CccaDialerTable_Object = MibTable
cccaDialerTable = _CccaDialerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10)
)
if mibBuilder.loadTexts:
    cccaDialerTable.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerTable.setDescription("The Dialer table lists each enterprise contact center application Outbound Option Dialer component configured on this server. Each entry in the table defines a separate Dialer functional component. The Dialer table has a sparse dependent relationship with the component table. The instance number acts as the primary index for the Dialer table in order to properly relate a Dialer component entry to the appropriate instance entry. The component index acts as the secondary index, relating the entry to the corresponding entry in the component table. The SNMP agent constructs the Dialer table at startup. Since a Dialer can only be configured while the enterprise contact center application is stopped, Dialer table entries cannot be added to or deleted from the table either by the agent or the management station when the application is running. The agent will update Dialer entry objects as their values change when the application is running. All objects in this table are read-only to the management station.")
_CccaDialerEntry_Object = MibTableRow
cccaDialerEntry = _CccaDialerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1)
)
cccaDialerEntry.setIndexNames(
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceNumber"),
    (0, "CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentIndex"),
)
if mibBuilder.loadTexts:
    cccaDialerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerEntry.setDescription("Each dialer entry represents an enterprise contact center application Outbound Option Dialer functional component configured on the server. The dialer component maximizes the resources in a contact center by dialing several customers per agent. The dialer component resides on the peripheral gateway (PG) server, where it does the following: - Dials customers - Reserves agents - Performs call classification - Calculates agent availability - Keeps outbound dialing at a level where the abandon rate is below the maximum allowed abandon rate The objects in the dialer entry provide information about dependent components, performance metrics and port usage.")
_CccaDialerCampaignMgrName_Type = InetAddressDNS
_CccaDialerCampaignMgrName_Object = MibTableColumn
cccaDialerCampaignMgrName = _CccaDialerCampaignMgrName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 1),
    _CccaDialerCampaignMgrName_Type()
)
cccaDialerCampaignMgrName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerCampaignMgrName.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerCampaignMgrName.setDescription("The dialer campaign manager name object holds the host name or IP address of the Outbound Option Campaign Manager to which this dialer is associated. The dialer connects to the campaign manager to exchange data related to an outbound dialing campaign.")
_CccaDialerCampaignMgrStatus_Type = CcaComponentStatus
_CccaDialerCampaignMgrStatus_Object = MibTableColumn
cccaDialerCampaignMgrStatus = _CccaDialerCampaignMgrStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 2),
    _CccaDialerCampaignMgrStatus_Type()
)
cccaDialerCampaignMgrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerCampaignMgrStatus.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerCampaignMgrStatus.setDescription("The dialer campaign manager status indicates the current connection status between this dialer and the Outbound Option Campaign Manager component which is co-resident with the logger (side A).")
_CccaDialerCtiServerAName_Type = InetAddressDNS
_CccaDialerCtiServerAName_Object = MibTableColumn
cccaDialerCtiServerAName = _CccaDialerCtiServerAName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 3),
    _CccaDialerCtiServerAName_Type()
)
cccaDialerCtiServerAName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerCtiServerAName.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerCtiServerAName.setDescription("The dialer CTI server A name object holds the host name or IP address of the contact center application CTI Server side A functional component which this dialer is dependent upon. The dialer connects to the CTI Server to monitor skill group statistics (to choose an agent) and execute call control once an available agent is selected.")
_CccaDialerCtiServerBName_Type = InetAddressDNS
_CccaDialerCtiServerBName_Object = MibTableColumn
cccaDialerCtiServerBName = _CccaDialerCtiServerBName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 4),
    _CccaDialerCtiServerBName_Type()
)
cccaDialerCtiServerBName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerCtiServerBName.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerCtiServerBName.setDescription("The dialer CTI server B name object holds the host name or IP address of the contact center application CTI server side B functional component which this dialer is dependent upon. The dialer connects to the CTI server to monitor skill group statistics (to choose an agent) and execute call control once an available agent is selected.")
_CccaDialerCtiServerStatus_Type = CcaComponentStatus
_CccaDialerCtiServerStatus_Object = MibTableColumn
cccaDialerCtiServerStatus = _CccaDialerCtiServerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 5),
    _CccaDialerCtiServerStatus_Type()
)
cccaDialerCtiServerStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerCtiServerStatus.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerCtiServerStatus.setDescription("The dialer CTI server status indicates the current connection status between this dialer and the active CTI server component.")
_CccaDialerMediaRouterStatus_Type = CcaComponentStatus
_CccaDialerMediaRouterStatus_Object = MibTableColumn
cccaDialerMediaRouterStatus = _CccaDialerMediaRouterStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 6),
    _CccaDialerMediaRouterStatus_Type()
)
cccaDialerMediaRouterStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerMediaRouterStatus.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerMediaRouterStatus.setDescription("The dialer media router status indicates the current connection status between this dialer and the Media Routing (MR) Peripheral Interface Manager (PIM) component. The dialer uses the MR PIM interface to reserve an available agent as a recipient for a dialed customer call.")
_CccaDialerQueueDepth_Type = Gauge32
_CccaDialerQueueDepth_Object = MibTableColumn
cccaDialerQueueDepth = _CccaDialerQueueDepth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 7),
    _CccaDialerQueueDepth_Type()
)
cccaDialerQueueDepth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerQueueDepth.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerQueueDepth.setUnits("messages")
if mibBuilder.loadTexts:
    cccaDialerQueueDepth.setDescription("The dialer is a multithreaded process which communicates between threads using inter-thread messaging. The queue depth object indicates how many messages are currently queued for the main dispatch thread. When this object is used in combination with the average queue time object, message processing performance can be gauged. By default, the dialer process will deliberately restart when this value exceeds 10,000 messages.")
_CccaDialerAvgQueueTime_Type = Gauge32
_CccaDialerAvgQueueTime_Object = MibTableColumn
cccaDialerAvgQueueTime = _CccaDialerAvgQueueTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 8),
    _CccaDialerAvgQueueTime_Type()
)
cccaDialerAvgQueueTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerAvgQueueTime.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerAvgQueueTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cccaDialerAvgQueueTime.setDescription("The dialer is a multithreaded process that communicates between threads using messaging. There is one main dispatch thread that is involved in most message processing. The average queue time shows the average amount of time (in milliseconds) that a message spent in the queue before being de-queued for processing. When this object used in combination with the queue depth object, message processing performance can be gauged.")
_CccaDialerTalkingAgents_Type = Gauge32
_CccaDialerTalkingAgents_Object = MibTableColumn
cccaDialerTalkingAgents = _CccaDialerTalkingAgents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 9),
    _CccaDialerTalkingAgents_Type()
)
cccaDialerTalkingAgents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerTalkingAgents.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerTalkingAgents.setUnits("agents")
if mibBuilder.loadTexts:
    cccaDialerTalkingAgents.setDescription("For an agent campaign, the dialer places calls to customers and transfers those customer calls to agents. The talking agents object indicates how many agents are currently talking in the monitored campaign skill group.")
_CccaDialerCallAttemptsPerSec_Type = Gauge32
_CccaDialerCallAttemptsPerSec_Object = MibTableColumn
cccaDialerCallAttemptsPerSec = _CccaDialerCallAttemptsPerSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 10),
    _CccaDialerCallAttemptsPerSec_Type()
)
cccaDialerCallAttemptsPerSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerCallAttemptsPerSec.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerCallAttemptsPerSec.setUnits("calls")
if mibBuilder.loadTexts:
    cccaDialerCallAttemptsPerSec.setDescription("The call attempts per second object tracks how many calls the dialer is placing per second, rounded to the nearest integer. If the dialing rate is too high, it can result in network congestion on the voice network which can result in inefficient dialing.")
_CccaDialerConfiguredPorts_Type = Gauge32
_CccaDialerConfiguredPorts_Object = MibTableColumn
cccaDialerConfiguredPorts = _CccaDialerConfiguredPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 11),
    _CccaDialerConfiguredPorts_Type()
)
cccaDialerConfiguredPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerConfiguredPorts.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerConfiguredPorts.setUnits("ports")
if mibBuilder.loadTexts:
    cccaDialerConfiguredPorts.setDescription("The dialer configured ports object is a count of the total number of ports that have been configured for placing calls to customers and for transferring calls to agents during outbound calling campaigns. During normal operation, the dialer configured ports object value is equal to a sum of busy and idle ports.")
_CccaDialerBusyCustomerPorts_Type = Gauge32
_CccaDialerBusyCustomerPorts_Object = MibTableColumn
cccaDialerBusyCustomerPorts = _CccaDialerBusyCustomerPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 12),
    _CccaDialerBusyCustomerPorts_Type()
)
cccaDialerBusyCustomerPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerBusyCustomerPorts.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerBusyCustomerPorts.setUnits("ports")
if mibBuilder.loadTexts:
    cccaDialerBusyCustomerPorts.setDescription("The dialer busy customer ports object is a count of the number of ports currently in use for customer calls. The port is the unit on the dialer that places calls to reserve agents and to contact customers.")
_CccaDialerBusyReservationPorts_Type = Gauge32
_CccaDialerBusyReservationPorts_Object = MibTableColumn
cccaDialerBusyReservationPorts = _CccaDialerBusyReservationPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 13),
    _CccaDialerBusyReservationPorts_Type()
)
cccaDialerBusyReservationPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerBusyReservationPorts.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerBusyReservationPorts.setUnits("ports")
if mibBuilder.loadTexts:
    cccaDialerBusyReservationPorts.setDescription("The dialer busy reservation ports object tracks how many ports are currently busy reserving agents. The port is the unit on the dialer that places calls to reserve agents and to contact customers.")
_CccaDialerIdlePorts_Type = Gauge32
_CccaDialerIdlePorts_Object = MibTableColumn
cccaDialerIdlePorts = _CccaDialerIdlePorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 14),
    _CccaDialerIdlePorts_Type()
)
cccaDialerIdlePorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerIdlePorts.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerIdlePorts.setUnits("ports")
if mibBuilder.loadTexts:
    cccaDialerIdlePorts.setDescription("The dialer idle ports object is a count of the number of ports that are currently idle, i.e. there are no calls to customers or to agents using these ports and they are available to the dialer for placing new calls.")
_CccaDialerBlockedPorts_Type = Gauge32
_CccaDialerBlockedPorts_Object = MibTableColumn
cccaDialerBlockedPorts = _CccaDialerBlockedPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 3, 10, 1, 15),
    _CccaDialerBlockedPorts_Type()
)
cccaDialerBlockedPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cccaDialerBlockedPorts.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerBlockedPorts.setUnits("ports")
if mibBuilder.loadTexts:
    cccaDialerBlockedPorts.setDescription("The dialer blocked ports object is a count of the number of ports that are currently unusable for placing calls. A blocked port may be an impaired or inoperable port or one that has a 'stuck' call that has not been dropped. A 'stuck' call is a call that has been identified by the application as exceeding a duration threshold.")
_CccaNotificationInfo_ObjectIdentity = ObjectIdentity
cccaNotificationInfo = _CccaNotificationInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 4)
)
_CccaEventComponentId_Type = SnmpAdminString
_CccaEventComponentId_Object = MibScalar
cccaEventComponentId = _CccaEventComponentId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 4, 1),
    _CccaEventComponentId_Type()
)
cccaEventComponentId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cccaEventComponentId.setStatus("current")
if mibBuilder.loadTexts:
    cccaEventComponentId.setDescription("The event component ID specifies a unique identifier used to correlate multiple notifications generated by a single enterprise contact center application functional component or subcomponent. A functional component constructs its unique identifier based upon configured parameters; all notifications by that component will include this event component ID.")


class _CccaEventState_Type(Integer32):
    """Custom type cccaEventState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              2,
              4,
              9)
        )
    )
    namedValues = NamedValues(
        *(("clear", 0),
          ("applicationError", 2),
          ("raise", 4),
          ("singleStateRaise", 9))
    )


_CccaEventState_Type.__name__ = "Integer32"
_CccaEventState_Object = MibScalar
cccaEventState = _CccaEventState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 4, 2),
    _CccaEventState_Type()
)
cccaEventState.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cccaEventState.setStatus("current")
if mibBuilder.loadTexts:
    cccaEventState.setDescription("The event state object identifies the state (not to be confused with severity) of the notification and potentially the current state of the functional component that generated the notification. The possible states are: 'clear': The clear state indicates that the condition which generated a previous raise notification has been resolved. 'applicationError': The application error state alerts the recipient that an error exists in the enterprise contact center application but that the error does not affect the operational status of the functional component. 'raise': A raise state identifies a notification received as a result of a health-impacting condition, such as a process failure. A subsequent clear state notification will follow when the error condition is resolved. 'singleStateRaise': The single state raise state indicates that a health-impacting error has occurred and that a subsequent clear state notification will not be forthcoming. An example of a single state raise condition is an application configuration error that requires the system to be stopped and the problem resolved by an administrator before the affected component will function properly.")
_CccaEventMessageId_Type = Unsigned32
_CccaEventMessageId_Object = MibScalar
cccaEventMessageId = _CccaEventMessageId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 4, 3),
    _CccaEventMessageId_Type()
)
cccaEventMessageId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cccaEventMessageId.setStatus("current")
if mibBuilder.loadTexts:
    cccaEventMessageId.setDescription("The event message ID is the unique notification message identifier (value) that was assigned by the enterprise contact center application. This identifier is unique for each different notification but consistent for each instance of the same notification.")
_CccaEventOriginatingNode_Type = SnmpAdminString
_CccaEventOriginatingNode_Object = MibScalar
cccaEventOriginatingNode = _CccaEventOriginatingNode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 4, 4),
    _CccaEventOriginatingNode_Type()
)
cccaEventOriginatingNode.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cccaEventOriginatingNode.setStatus("current")
if mibBuilder.loadTexts:
    cccaEventOriginatingNode.setDescription("The event originating node objects specifies the application- defined name of the enterprise contact center application functional component that generated this notification. This name will vary, both in content and in format, based on the component that generated the notification. For example, the name for a router component may be 'RouterA', a combination of the component identification and the 'side' identifier, while the name 'PG1A' is a combination of the peripheral gateway acronym followed by the peripheral gateway number and the 'side' identifier.")


class _CccaEventOriginatingNodeType_Type(Integer32):
    """Custom type cccaEventOriginatingNodeType based on Integer32"""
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
        *(("unknown", 0),
          ("router", 1),
          ("pg", 2),
          ("nic", 3),
          ("aw", 4),
          ("logger", 5),
          ("listener", 6),
          ("cg", 7),
          ("ba", 8))
    )


_CccaEventOriginatingNodeType_Type.__name__ = "Integer32"
_CccaEventOriginatingNodeType_Object = MibScalar
cccaEventOriginatingNodeType = _CccaEventOriginatingNodeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 4, 5),
    _CccaEventOriginatingNodeType_Type()
)
cccaEventOriginatingNodeType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cccaEventOriginatingNodeType.setStatus("current")
if mibBuilder.loadTexts:
    cccaEventOriginatingNodeType.setDescription("The event originating node type indicates the type of enterprise contact center application functional component or subcomponent that generated this notification. The node types are: 'unknown': The notification originates from an unknown source. 'router': The notification was generated by the router functional component. 'pg': The notification was generated by the peripheral gateway functional component. 'nic': The notification was generated by the network interface controller functional component. 'aw': The notification was generated by the administrator workstation functional component. 'logger': The notification was generated by the logger functional component. 'listener': The notification was generated by the listener functional component. The listener is an enterprise contact center application process that collects event messages from the logger for display in a Cisco proprietary event management application that is part of the Remote Management Suite (RMS). 'cg': The notification was generated by the CTI gateway functional component. 'ba': The notification was generated by the Blended Agent functional component. Blended Agent is an enterprise contact center 'outbound option' functional component that manages campaigns of outbound dialing.")
_CccaEventOriginatingProcessName_Type = SnmpAdminString
_CccaEventOriginatingProcessName_Object = MibScalar
cccaEventOriginatingProcessName = _CccaEventOriginatingProcessName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 4, 6),
    _CccaEventOriginatingProcessName_Type()
)
cccaEventOriginatingProcessName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cccaEventOriginatingProcessName.setStatus("current")
if mibBuilder.loadTexts:
    cccaEventOriginatingProcessName.setDescription("Each enterprise contact center application functional component includes one or more operating system processes, each of which performs a specific function. The event originating process object identifies the name of the application process that generated this notification.")
_CccaEventOriginatingSide_Type = CcaComponentSide
_CccaEventOriginatingSide_Object = MibScalar
cccaEventOriginatingSide = _CccaEventOriginatingSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 4, 7),
    _CccaEventOriginatingSide_Type()
)
cccaEventOriginatingSide.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cccaEventOriginatingSide.setStatus("current")
if mibBuilder.loadTexts:
    cccaEventOriginatingSide.setDescription("The event originating side object specifies the enterprise contact center application functional component fault tolerant side (either 'A' or 'B') that generated this notification.")
_CccaEventDmpId_Type = Integer32
_CccaEventDmpId_Object = MibScalar
cccaEventDmpId = _CccaEventDmpId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 4, 8),
    _CccaEventDmpId_Type()
)
cccaEventDmpId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cccaEventDmpId.setStatus("current")
if mibBuilder.loadTexts:
    cccaEventDmpId.setDescription("The Device Management Protocol (DMP) is a session layer protocol used for network communication between enterprise contact center application functional components. The DMP ID uniquely identifies the session layer addresses of an application functional component. A single component may have multiple DMP IDs since a functional component will communicate with other functional components (or its duplex pair) via multiple physical network interfaces and maintain multiple DMP session connections on each interface. Should a communications failure occur, the event DMP ID identifies the physical and logical address that the error occurred.")


class _CccaEventSeverity_Type(Integer32):
    """Custom type cccaEventSeverity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("informational", 1),
          ("warning", 2),
          ("error", 3))
    )


_CccaEventSeverity_Type.__name__ = "Integer32"
_CccaEventSeverity_Object = MibScalar
cccaEventSeverity = _CccaEventSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 4, 9),
    _CccaEventSeverity_Type()
)
cccaEventSeverity.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cccaEventSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cccaEventSeverity.setDescription("The event severity object indicates the severity level of this notification. The severity levels are: 'informational': The notification contains important health or operational state information that is valuable to an administrator, however, the event itself does not indicate a failure or impairment condition. 'warning': The notification contains serious health or operational state information that could be a precursor to system impairment or eventual failure. 'error': The notification contains critical health or operational state information and indicates that the system has experienced an impairment and/or a functional failure.")
_CccaEventTimestamp_Type = DateAndTime
_CccaEventTimestamp_Object = MibScalar
cccaEventTimestamp = _CccaEventTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 4, 10),
    _CccaEventTimestamp_Type()
)
cccaEventTimestamp.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cccaEventTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cccaEventTimestamp.setDescription("The event time stamp object specifies the date and time that the notification was generated on the originating node. All notification timestamps are in Greenwich Mean Time (GMT).")
_CccaEventText_Type = SnmpAdminString
_CccaEventText_Object = MibScalar
cccaEventText = _CccaEventText_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 1, 4, 11),
    _CccaEventText_Type()
)
cccaEventText.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cccaEventText.setStatus("current")
if mibBuilder.loadTexts:
    cccaEventText.setDescription("The event text is the full text of the notification. This text includes a description of the event that was generated, component state information and potentially a brief description of administrative action that may be necessary to correct the condition that caused the event to occur.")
_CiscoCcaMIBConform_ObjectIdentity = ObjectIdentity
ciscoCcaMIBConform = _CiscoCcaMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2)
)
_CiscoCcaMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCcaMIBCompliances = _CiscoCcaMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 1)
)
_CiscoCcaMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCcaMIBGroups = _CiscoCcaMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2)
)

# Managed Objects groups

cccaGeneralInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 1)
)
cccaGeneralInfoGroup.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDescription"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaVersion"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaTimeZoneName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaTimeZoneOffsetHours"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaTimeZoneOffsetMinutes"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaSupportToolsURL"))
)
if mibBuilder.loadTexts:
    cccaGeneralInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaGeneralInfoGroup.setDescription("The general info group defines the general enterprise contact center application information objects. All application servers will populate these objects.")

cccaInstanceTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 2)
)
cccaInstanceTableGroup.setObjects(
    ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceName")
)
if mibBuilder.loadTexts:
    cccaInstanceTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaInstanceTableGroup.setDescription("The instance table group defines the enterprise contact center application instance table objects.")

cccaComponentTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 3)
)
cccaComponentTableGroup.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentType"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentStatus"))
)
if mibBuilder.loadTexts:
    cccaComponentTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaComponentTableGroup.setDescription("The component table group defines the enterprise contact center application functional component table objects.")

cccaComponentElmtTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 4)
)
cccaComponentElmtTableGroup.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentElmtName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentElmtRunID"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentElmtStatus"))
)
if mibBuilder.loadTexts:
    cccaComponentElmtTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaComponentElmtTableGroup.setDescription("The component element table group defines the enterprise contact center application functional component element table objects.")

cccaRouterTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 5)
)
cccaRouterTableGroup.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterSide"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterCallsPerSec"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterAgentsLoggedOn"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterCallsInProgress"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterDuplexPairName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterNicCount"))
)
if mibBuilder.loadTexts:
    cccaRouterTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterTableGroup.setDescription("The router table group defines the enterprise contact center application router table objects.")

cccaNicTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 6)
)
cccaNicTableGroup.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaNicType"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaNicStatus"))
)
if mibBuilder.loadTexts:
    cccaNicTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaNicTableGroup.setDescription("The NIC table group defines the enterprise contact center application network interface controller table objects.")

cccaLoggerTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 7)
)
cccaLoggerTableGroup.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaLoggerSide"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaLoggerType"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaLoggerRouterSideAName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaLoggerRouterSideBName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaLoggerDuplexPairName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaLoggerHDSReplication"))
)
if mibBuilder.loadTexts:
    cccaLoggerTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaLoggerTableGroup.setDescription("The logger table group defines the enterprise contact center application logger table objects.")

cccaDistAwTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 8)
)
cccaDistAwTableGroup.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwSide"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwType"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwAdminSiteName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwRouterSideAName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwRouterSideBName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwLoggerSideAName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwLoggerSideBName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwDuplexPairName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwHDSEnabled"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwWebViewEnabled"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwWebViewServerName"))
)
if mibBuilder.loadTexts:
    cccaDistAwTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaDistAwTableGroup.setDescription("The distributor AW table group defines the enterprise contact center application distributor admin workstation table objects.")

cccaPgTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 9)
)
cccaPgTableGroup.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPgNumber"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPgSide"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPgRouterSideAName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPgRouterSideBName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPgDuplexPairName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPgPimCount"))
)
if mibBuilder.loadTexts:
    cccaPgTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaPgTableGroup.setDescription("The PG table group defines the enterprise contact center application peripheral gateway table objects.")

cccaPimTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 10)
)
cccaPimTableGroup.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPimPeripheralName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPimPeripheralType"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPimStatus"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPimPeripheralHostName"))
)
if mibBuilder.loadTexts:
    cccaPimTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaPimTableGroup.setDescription("The PIM table group defines the enterprise contact center application peripheral interface manager table objects.")

cccaCgTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 11)
)
cccaCgTableGroup.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCgNumber"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCgSide"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCgPgSideAName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCgPgSideBName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCgDuplexPairName"))
)
if mibBuilder.loadTexts:
    cccaCgTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaCgTableGroup.setDescription("The CG table group defines the enterprise contact center application CTI gateway table objects.")

cccaCtiOsTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 12)
)
cccaCtiOsTableGroup.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCtiOsServerName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCtiOsPeripheralName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCtiOsPeripheralType"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCtiOsCgSideAName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCtiOsCgSideBName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCtiOsPeerName"))
)
if mibBuilder.loadTexts:
    cccaCtiOsTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaCtiOsTableGroup.setDescription("The CTI OS table group defines the enterprise contact center application CTI object server table objects.")

cccaIcmNotificationInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 13)
)
cccaIcmNotificationInfoGroup.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventComponentId"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventState"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventMessageId"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventOriginatingNode"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventOriginatingNodeType"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventOriginatingProcessName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventOriginatingSide"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventDmpId"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventSeverity"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventTimestamp"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventText"))
)
if mibBuilder.loadTexts:
    cccaIcmNotificationInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaIcmNotificationInfoGroup.setDescription("The ICM notification info group defines the enterprise contact center application 'Cisco Unified Intelligent Contact Management' and 'Cisco Unified Contact Center' (Enterprise and Hosted) notification objects.")

cccaCampaignMgrTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 15)
)
cccaCampaignMgrTableGroup.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCampaignMgrDbUtilization"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCampaignMgrQueueDepth"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCampaignMgrAvgQueueTime"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCampaignMgrActiveDialers"))
)
if mibBuilder.loadTexts:
    cccaCampaignMgrTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaCampaignMgrTableGroup.setDescription("The Campaign Managers table group defines the enterprise contact center application Outbound Option Campaign Manager table objects.")

cccaDialerTableGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 16)
)
cccaDialerTableGroup.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerCampaignMgrName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerCampaignMgrStatus"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerCtiServerAName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerCtiServerBName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerCtiServerStatus"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerMediaRouterStatus"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerQueueDepth"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerAvgQueueTime"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerTalkingAgents"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerCallAttemptsPerSec"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerConfiguredPorts"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerBusyCustomerPorts"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerBusyReservationPorts"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerIdlePorts"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerBlockedPorts"))
)
if mibBuilder.loadTexts:
    cccaDialerTableGroup.setStatus("current")
if mibBuilder.loadTexts:
    cccaDialerTableGroup.setDescription("The Dialer table group defines the enterprise contact center application Outbound Option Dialer table objects.")

cccaGeneralInfoGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 17)
)
cccaGeneralInfoGroupSup1.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaWebSetupURL"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaNotificationsEnabled"))
)
if mibBuilder.loadTexts:
    cccaGeneralInfoGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cccaGeneralInfoGroupSup1.setDescription("The general info group sup1 objects supplement the general info group, which defines the general enterprise contact center application information objects. All application servers will populate these objects.")

cccaRouterTableGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 18)
)
cccaRouterTableGroupSup1.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterPGsEnabledCount"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterCallsInQueue"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterAppGwEnabled"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterDBWorkerEnabled"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterPublicHighAddr"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterPublicNonHighAddr"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterPrivateHighAddr"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterPrivateNonHighAddr"))
)
if mibBuilder.loadTexts:
    cccaRouterTableGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cccaRouterTableGroupSup1.setDescription("The router table group sup1 objects supplement the router table group, which defines the enterprise contact center application router table objects.")

cccaLoggerTableGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 19)
)
cccaLoggerTableGroupSup1.setObjects(
    ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaLoggerAvgDBWriteTime")
)
if mibBuilder.loadTexts:
    cccaLoggerTableGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cccaLoggerTableGroupSup1.setDescription("The logger table group sup1 object supplements the logger table group, which defines the enterprise contact center application logger table objects.")

cccaDistAwTableGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 20)
)
cccaDistAwTableGroupSup1.setObjects(
    ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwWebReskillingURL")
)
if mibBuilder.loadTexts:
    cccaDistAwTableGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cccaDistAwTableGroupSup1.setDescription("The distributor admin workstation table group sup1 object supplements the distributor admin workstation table group, which defines the enterprise contact center application distributor admin workstation table objects.")

cccaPgTableGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 21)
)
cccaPgTableGroupSup1.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPgCallsInProgress"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPgAgentsLoggedOn"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPgAgentsReady"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPgAgentsTalking"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPgID"))
)
if mibBuilder.loadTexts:
    cccaPgTableGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cccaPgTableGroupSup1.setDescription("The PG table group sup1 objects supplement the PG table group, which defines the enterprise contact center application peripheral gateway table objects.")

cccaCgTableGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 22)
)
cccaCgTableGroupSup1.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCgOpenSessions"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCgOtherSessions"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCgID"))
)
if mibBuilder.loadTexts:
    cccaCgTableGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cccaCgTableGroupSup1.setDescription("The CG table group sup1 objects supplement the CG table group, which defines the enterprise contact center application CTI gateway table objects.")

cccaCtiOsTableGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 23)
)
cccaCtiOsTableGroupSup1.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCtiOsActiveClients"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCtiOsActiveMonitors"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCtiOsCallsInProgress"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCtiOsCallsFailed"))
)
if mibBuilder.loadTexts:
    cccaCtiOsTableGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cccaCtiOsTableGroupSup1.setDescription("The CTI OS table group sup1 objects supplement the CTI OS table group, which defines the enterprise contact center application CTI object server table objects.")


# Notification objects

cccaIcmEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 0, 1)
)
cccaIcmEvent.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventComponentId"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventState"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventMessageId"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventOriginatingNode"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventOriginatingNodeType"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventOriginatingProcessName"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventOriginatingSide"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventDmpId"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventSeverity"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventTimestamp"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaEventText"))
)
if mibBuilder.loadTexts:
    cccaIcmEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cccaIcmEvent.setDescription("An ICM event is a notification that is sent by a functional component of the Cisco Unified Intelligent Contact Management and the Cisco Unified Contact Center, Enterprise and Hosted applications.")


# Notifications groups

cccaIcmEventsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 2, 14)
)
cccaIcmEventsGroup.setObjects(
    ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaIcmEvent")
)
if mibBuilder.loadTexts:
    cccaIcmEventsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cccaIcmEventsGroup.setDescription("The ICM events group defines the notification types identified in this MIB.")


# Agent capabilities


# Module compliance

ciscoCccaMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 1, 1)
)
ciscoCccaMIBComplianceRev1.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaGeneralInfoGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentElmtTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaNicTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaLoggerTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPgTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPimTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCgTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCtiOsTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaIcmNotificationInfoGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaIcmEventsGroup"))
)
if mibBuilder.loadTexts:
    ciscoCccaMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCccaMIBComplianceRev1.setDescription("This object is the compliance statement for entities which implement the Cisco Contact Center Applications MIB.")

ciscoCccaMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 473, 2, 1, 2)
)
ciscoCccaMIBComplianceRev2.setObjects(
      *(("CISCO-CONTACT-CENTER-APPS-MIB", "cccaGeneralInfoGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaGeneralInfoGroupSup1"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaInstanceTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaComponentElmtTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaRouterTableGroupSup1"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaNicTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaLoggerTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaLoggerTableGroupSup1"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDistAwTableGroupSup1"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPgTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPgTableGroupSup1"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaPimTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCgTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCgTableGroupSup1"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCtiOsTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCtiOsTableGroupSup1"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaIcmNotificationInfoGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaIcmEventsGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaCampaignMgrTableGroup"),
        ("CISCO-CONTACT-CENTER-APPS-MIB", "cccaDialerTableGroup"))
)
if mibBuilder.loadTexts:
    ciscoCccaMIBComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCccaMIBComplianceRev2.setDescription("This object is the compliance statement for entities which implement the Cisco Contact Center Applications MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CONTACT-CENTER-APPS-MIB",
    **{"CcaIndex": CcaIndex,
       "CcaComponentType": CcaComponentType,
       "CcaComponentStatus": CcaComponentStatus,
       "CcaComponentSide": CcaComponentSide,
       "CcaPeripheralType": CcaPeripheralType,
       "ciscoCcaMIB": ciscoCcaMIB,
       "ciscoCcaMIBNotifs": ciscoCcaMIBNotifs,
       "cccaIcmEvent": cccaIcmEvent,
       "ciscoCcaMIBObjects": ciscoCcaMIBObjects,
       "cccaGeneralInfo": cccaGeneralInfo,
       "cccaName": cccaName,
       "cccaDescription": cccaDescription,
       "cccaVersion": cccaVersion,
       "cccaTimeZoneName": cccaTimeZoneName,
       "cccaTimeZoneOffsetHours": cccaTimeZoneOffsetHours,
       "cccaTimeZoneOffsetMinutes": cccaTimeZoneOffsetMinutes,
       "cccaSupportToolsURL": cccaSupportToolsURL,
       "cccaWebSetupURL": cccaWebSetupURL,
       "cccaNotificationsEnabled": cccaNotificationsEnabled,
       "cccaComponents": cccaComponents,
       "cccaInstanceTable": cccaInstanceTable,
       "cccaInstanceEntry": cccaInstanceEntry,
       "cccaInstanceNumber": cccaInstanceNumber,
       "cccaInstanceName": cccaInstanceName,
       "cccaComponentTable": cccaComponentTable,
       "cccaComponentEntry": cccaComponentEntry,
       "cccaComponentIndex": cccaComponentIndex,
       "cccaComponentType": cccaComponentType,
       "cccaComponentName": cccaComponentName,
       "cccaComponentStatus": cccaComponentStatus,
       "cccaComponentElmtTable": cccaComponentElmtTable,
       "cccaComponentElmtEntry": cccaComponentElmtEntry,
       "cccaComponentElmtIndex": cccaComponentElmtIndex,
       "cccaComponentElmtName": cccaComponentElmtName,
       "cccaComponentElmtRunID": cccaComponentElmtRunID,
       "cccaComponentElmtStatus": cccaComponentElmtStatus,
       "cccaComponentInfo": cccaComponentInfo,
       "cccaRouterTable": cccaRouterTable,
       "cccaRouterEntry": cccaRouterEntry,
       "cccaRouterSide": cccaRouterSide,
       "cccaRouterCallsPerSec": cccaRouterCallsPerSec,
       "cccaRouterAgentsLoggedOn": cccaRouterAgentsLoggedOn,
       "cccaRouterCallsInProgress": cccaRouterCallsInProgress,
       "cccaRouterDuplexPairName": cccaRouterDuplexPairName,
       "cccaRouterNicCount": cccaRouterNicCount,
       "cccaRouterPGsEnabledCount": cccaRouterPGsEnabledCount,
       "cccaRouterCallsInQueue": cccaRouterCallsInQueue,
       "cccaRouterAppGwEnabled": cccaRouterAppGwEnabled,
       "cccaRouterDBWorkerEnabled": cccaRouterDBWorkerEnabled,
       "cccaRouterPublicHighAddr": cccaRouterPublicHighAddr,
       "cccaRouterPublicNonHighAddr": cccaRouterPublicNonHighAddr,
       "cccaRouterPrivateHighAddr": cccaRouterPrivateHighAddr,
       "cccaRouterPrivateNonHighAddr": cccaRouterPrivateNonHighAddr,
       "cccaNicTable": cccaNicTable,
       "cccaNicEntry": cccaNicEntry,
       "cccaNicIndex": cccaNicIndex,
       "cccaNicType": cccaNicType,
       "cccaNicStatus": cccaNicStatus,
       "cccaLoggerTable": cccaLoggerTable,
       "cccaLoggerEntry": cccaLoggerEntry,
       "cccaLoggerSide": cccaLoggerSide,
       "cccaLoggerType": cccaLoggerType,
       "cccaLoggerRouterSideAName": cccaLoggerRouterSideAName,
       "cccaLoggerRouterSideBName": cccaLoggerRouterSideBName,
       "cccaLoggerDuplexPairName": cccaLoggerDuplexPairName,
       "cccaLoggerHDSReplication": cccaLoggerHDSReplication,
       "cccaLoggerAvgDBWriteTime": cccaLoggerAvgDBWriteTime,
       "cccaDistAwTable": cccaDistAwTable,
       "cccaDistAwEntry": cccaDistAwEntry,
       "cccaDistAwSide": cccaDistAwSide,
       "cccaDistAwType": cccaDistAwType,
       "cccaDistAwAdminSiteName": cccaDistAwAdminSiteName,
       "cccaDistAwRouterSideAName": cccaDistAwRouterSideAName,
       "cccaDistAwRouterSideBName": cccaDistAwRouterSideBName,
       "cccaDistAwLoggerSideAName": cccaDistAwLoggerSideAName,
       "cccaDistAwLoggerSideBName": cccaDistAwLoggerSideBName,
       "cccaDistAwDuplexPairName": cccaDistAwDuplexPairName,
       "cccaDistAwHDSEnabled": cccaDistAwHDSEnabled,
       "cccaDistAwWebViewEnabled": cccaDistAwWebViewEnabled,
       "cccaDistAwWebViewServerName": cccaDistAwWebViewServerName,
       "cccaDistAwWebReskillingURL": cccaDistAwWebReskillingURL,
       "cccaPgTable": cccaPgTable,
       "cccaPgEntry": cccaPgEntry,
       "cccaPgNumber": cccaPgNumber,
       "cccaPgSide": cccaPgSide,
       "cccaPgRouterSideAName": cccaPgRouterSideAName,
       "cccaPgRouterSideBName": cccaPgRouterSideBName,
       "cccaPgDuplexPairName": cccaPgDuplexPairName,
       "cccaPgPimCount": cccaPgPimCount,
       "cccaPgCallsInProgress": cccaPgCallsInProgress,
       "cccaPgAgentsLoggedOn": cccaPgAgentsLoggedOn,
       "cccaPgAgentsReady": cccaPgAgentsReady,
       "cccaPgAgentsTalking": cccaPgAgentsTalking,
       "cccaPgID": cccaPgID,
       "cccaPimTable": cccaPimTable,
       "cccaPimEntry": cccaPimEntry,
       "cccaPimNumber": cccaPimNumber,
       "cccaPimPeripheralName": cccaPimPeripheralName,
       "cccaPimPeripheralType": cccaPimPeripheralType,
       "cccaPimStatus": cccaPimStatus,
       "cccaPimPeripheralHostName": cccaPimPeripheralHostName,
       "cccaCgTable": cccaCgTable,
       "cccaCgEntry": cccaCgEntry,
       "cccaCgNumber": cccaCgNumber,
       "cccaCgSide": cccaCgSide,
       "cccaCgPgSideAName": cccaCgPgSideAName,
       "cccaCgPgSideBName": cccaCgPgSideBName,
       "cccaCgDuplexPairName": cccaCgDuplexPairName,
       "cccaCgOpenSessions": cccaCgOpenSessions,
       "cccaCgOtherSessions": cccaCgOtherSessions,
       "cccaCgID": cccaCgID,
       "cccaCtiOsTable": cccaCtiOsTable,
       "cccaCtiOsEntry": cccaCtiOsEntry,
       "cccaCtiOsServerName": cccaCtiOsServerName,
       "cccaCtiOsPeripheralName": cccaCtiOsPeripheralName,
       "cccaCtiOsPeripheralType": cccaCtiOsPeripheralType,
       "cccaCtiOsCgSideAName": cccaCtiOsCgSideAName,
       "cccaCtiOsCgSideBName": cccaCtiOsCgSideBName,
       "cccaCtiOsPeerName": cccaCtiOsPeerName,
       "cccaCtiOsActiveClients": cccaCtiOsActiveClients,
       "cccaCtiOsActiveMonitors": cccaCtiOsActiveMonitors,
       "cccaCtiOsCallsInProgress": cccaCtiOsCallsInProgress,
       "cccaCtiOsCallsFailed": cccaCtiOsCallsFailed,
       "cccaCampaignMgrTable": cccaCampaignMgrTable,
       "cccaCampaignMgrEntry": cccaCampaignMgrEntry,
       "cccaCampaignMgrDbUtilization": cccaCampaignMgrDbUtilization,
       "cccaCampaignMgrQueueDepth": cccaCampaignMgrQueueDepth,
       "cccaCampaignMgrAvgQueueTime": cccaCampaignMgrAvgQueueTime,
       "cccaCampaignMgrActiveDialers": cccaCampaignMgrActiveDialers,
       "cccaDialerTable": cccaDialerTable,
       "cccaDialerEntry": cccaDialerEntry,
       "cccaDialerCampaignMgrName": cccaDialerCampaignMgrName,
       "cccaDialerCampaignMgrStatus": cccaDialerCampaignMgrStatus,
       "cccaDialerCtiServerAName": cccaDialerCtiServerAName,
       "cccaDialerCtiServerBName": cccaDialerCtiServerBName,
       "cccaDialerCtiServerStatus": cccaDialerCtiServerStatus,
       "cccaDialerMediaRouterStatus": cccaDialerMediaRouterStatus,
       "cccaDialerQueueDepth": cccaDialerQueueDepth,
       "cccaDialerAvgQueueTime": cccaDialerAvgQueueTime,
       "cccaDialerTalkingAgents": cccaDialerTalkingAgents,
       "cccaDialerCallAttemptsPerSec": cccaDialerCallAttemptsPerSec,
       "cccaDialerConfiguredPorts": cccaDialerConfiguredPorts,
       "cccaDialerBusyCustomerPorts": cccaDialerBusyCustomerPorts,
       "cccaDialerBusyReservationPorts": cccaDialerBusyReservationPorts,
       "cccaDialerIdlePorts": cccaDialerIdlePorts,
       "cccaDialerBlockedPorts": cccaDialerBlockedPorts,
       "cccaNotificationInfo": cccaNotificationInfo,
       "cccaEventComponentId": cccaEventComponentId,
       "cccaEventState": cccaEventState,
       "cccaEventMessageId": cccaEventMessageId,
       "cccaEventOriginatingNode": cccaEventOriginatingNode,
       "cccaEventOriginatingNodeType": cccaEventOriginatingNodeType,
       "cccaEventOriginatingProcessName": cccaEventOriginatingProcessName,
       "cccaEventOriginatingSide": cccaEventOriginatingSide,
       "cccaEventDmpId": cccaEventDmpId,
       "cccaEventSeverity": cccaEventSeverity,
       "cccaEventTimestamp": cccaEventTimestamp,
       "cccaEventText": cccaEventText,
       "ciscoCcaMIBConform": ciscoCcaMIBConform,
       "ciscoCcaMIBCompliances": ciscoCcaMIBCompliances,
       "ciscoCccaMIBComplianceRev1": ciscoCccaMIBComplianceRev1,
       "ciscoCccaMIBComplianceRev2": ciscoCccaMIBComplianceRev2,
       "ciscoCcaMIBGroups": ciscoCcaMIBGroups,
       "cccaGeneralInfoGroup": cccaGeneralInfoGroup,
       "cccaInstanceTableGroup": cccaInstanceTableGroup,
       "cccaComponentTableGroup": cccaComponentTableGroup,
       "cccaComponentElmtTableGroup": cccaComponentElmtTableGroup,
       "cccaRouterTableGroup": cccaRouterTableGroup,
       "cccaNicTableGroup": cccaNicTableGroup,
       "cccaLoggerTableGroup": cccaLoggerTableGroup,
       "cccaDistAwTableGroup": cccaDistAwTableGroup,
       "cccaPgTableGroup": cccaPgTableGroup,
       "cccaPimTableGroup": cccaPimTableGroup,
       "cccaCgTableGroup": cccaCgTableGroup,
       "cccaCtiOsTableGroup": cccaCtiOsTableGroup,
       "cccaIcmNotificationInfoGroup": cccaIcmNotificationInfoGroup,
       "cccaIcmEventsGroup": cccaIcmEventsGroup,
       "cccaCampaignMgrTableGroup": cccaCampaignMgrTableGroup,
       "cccaDialerTableGroup": cccaDialerTableGroup,
       "cccaGeneralInfoGroupSup1": cccaGeneralInfoGroupSup1,
       "cccaRouterTableGroupSup1": cccaRouterTableGroupSup1,
       "cccaLoggerTableGroupSup1": cccaLoggerTableGroupSup1,
       "cccaDistAwTableGroupSup1": cccaDistAwTableGroupSup1,
       "cccaPgTableGroupSup1": cccaPgTableGroupSup1,
       "cccaCgTableGroupSup1": cccaCgTableGroupSup1,
       "cccaCtiOsTableGroupSup1": cccaCtiOsTableGroupSup1}
)
